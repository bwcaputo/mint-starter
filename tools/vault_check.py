#!/usr/bin/env python3
"""vault_check.py: read-only health check for a Markdown vault.

Checks every note for the rules in _meta/operating-instructions.md:

  errors    missing frontmatter or required fields, bad dates, unknown type,
            project hub without a valid status, filenames with spaces or odd
            characters, relative-path wiki-links, links that resolve to nothing,
            text that looks like an API key, access token or private key
  warnings  more than four tags, links whose name matches more than one note
  info      orphan notes (nothing links to them)

It changes nothing. Standard library only, Python 3.8+.

Usage:
    python3 tools/vault_check.py                 # check the vault this file sits in
    python3 tools/vault_check.py /path/to/vault  # check another vault
    python3 tools/vault_check.py --json          # machine-readable output
    python3 tools/vault_check.py --strict        # warnings also fail the run

Exit code 0 when there are no errors, 1 otherwise.
"""
import argparse
import json
import os
import re
import sys
from collections import defaultdict

REQUIRED = ("created", "updated", "type", "tags")
TYPES = {"project", "person", "resource", "inbox", "daily", "area"}
STATUSES = {"active", "on-hold", "shipped", "archived"}
MAX_TAGS = 4

# Folders that are not notes.
SKIP_DIRS = {".git", ".obsidian", ".trash", ".smart-env", ".gemini", ".claude",
             "node_modules", "automation", "tools", "mcp", "docs"}
# Repo documents at the vault root that are not notes.
ROOT_DOCS = {"readme.md", "agents.md", "claude.md", "gemini.md", "license.md",
             "contributing.md"}
# Placeholders live here, so nothing in it is checked.
TEMPLATE_DIR = "_meta/templates"
# Orphan reporting skips these: nothing is expected to link to them.
ORPHAN_SKIP_PREFIXES = ("60-Daily-Notes/", "_meta/", "40-Archive/")

# Shapes of common credentials. A vault gets read by every tool you connect, so a
# secret in a note is a secret shared. Matches are reported by kind and line only.
SECRET_PATTERNS = (
    ("API key (sk-...)", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}")),
    ("GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{22,})")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
)
SECRET_SCAN_EXT = (".md", ".txt", ".json", ".yaml", ".yml", ".csv", ".env", ".toml")
SECRET_SCAN_MAX_BYTES = 2_000_000

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
NAME_RE = re.compile(r"^[A-Za-z0-9._-]+$")
LINK_RE = re.compile(r"!?\[\[([^\[\]]+?)\]\]")
FENCE_RE = re.compile(r"^(```|~~~)")
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")


def read_text(path):
    with open(path, "r", encoding="utf-8-sig", errors="replace") as handle:
        return handle.read().replace("\r\n", "\n")


def split_frontmatter(text):
    """Return (frontmatter lines or None, body)."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    block = text[4:end]
    rest = text[end + 4:]
    # The closing fence must sit on its own line.
    if rest and not rest.startswith("\n"):
        return None, text
    return block.split("\n"), rest.lstrip("\n")


def unquote(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def parse_frontmatter(lines):
    """Parse the small YAML subset a vault uses: scalars, inline lists, block lists."""
    data = {}
    key = None
    for raw in lines:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        item = re.match(r"^\s+-\s*(.*)$", raw) or re.match(r"^-\s+(.*)$", raw)
        if item and key is not None and isinstance(data.get(key), list):
            data[key].append(unquote(item.group(1)))
            continue
        pair = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", raw)
        if not pair:
            continue
        key, value = pair.group(1), pair.group(2).strip()
        # Drop a trailing comment on unquoted scalars: "status: active  # hubs only".
        if value and value[0] not in "\"'[" and " #" in value:
            value = value.split(" #", 1)[0].strip()
        if value == "":
            data[key] = []          # a block list or an empty value follows
        elif value.startswith("[") and value.endswith("]"):
            inner = value[1:-1].strip()
            data[key] = [unquote(part) for part in inner.split(",") if part.strip()] if inner else []
        else:
            data[key] = unquote(value)
    return data


def strip_code(text):
    """Remove fenced blocks and inline code so example links are not checked."""
    kept, fenced = [], False
    for line in text.split("\n"):
        if FENCE_RE.match(line.strip()):
            fenced = not fenced
            continue
        if not fenced:
            kept.append(line)
    return INLINE_CODE_RE.sub("", "\n".join(kept))


def link_target(raw):
    """'Name\\|alias', 'Name#heading', 'Name^block' -> 'Name'."""
    target = raw.replace("\\|", "|").split("|", 1)[0]
    target = target.split("#", 1)[0].split("^", 1)[0]
    return target.strip()


def collect(vault):
    notes, files = [], []
    for root, dirs, names in os.walk(vault):
        rel_root = os.path.relpath(root, vault).replace(os.sep, "/")
        rel_root = "" if rel_root == "." else rel_root
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(names):
            rel = f"{rel_root}/{name}" if rel_root else name
            files.append(rel)
            if name.lower().endswith(".md"):
                notes.append(rel)
    return notes, files


def check(vault):
    notes, files = collect(vault)
    errors, warnings = [], []

    by_stem = defaultdict(list)      # lowercased note name -> paths
    by_name = defaultdict(list)      # lowercased file name -> paths
    by_path = {}                     # lowercased path, with and without .md
    for rel in files:
        by_name[os.path.basename(rel).lower()].append(rel)
        by_path[rel.lower()] = rel
        if rel.lower().endswith(".md"):
            by_stem[os.path.basename(rel)[:-3].lower()].append(rel)
            by_path[rel[:-3].lower()] = rel

    def resolve(target):
        """Return the list of files a link target could mean."""
        low = target.lower().lstrip("/")
        if "/" in low:
            if low in by_path:
                return [by_path[low]]
            return [p for key, p in by_path.items() if key.endswith("/" + low)]
        if low in by_stem:
            return by_stem[low]
        return by_name.get(low, [])

    incoming = defaultdict(set)
    link_count = 0
    checked = 0

    for rel in notes:
        in_templates = rel.startswith(TEMPLATE_DIR + "/")
        is_root_doc = "/" not in rel and rel.lower() in ROOT_DOCS
        name = os.path.basename(rel)
        text = read_text(os.path.join(vault, rel))

        if not in_templates and not NAME_RE.match(name):
            errors.append((rel, "filename has spaces or characters outside letters, digits, dot, hyphen, underscore"))

        if not in_templates and not is_root_doc:
            checked += 1
            fm_lines, _body = split_frontmatter(text)
            if fm_lines is None:
                errors.append((rel, "no frontmatter block"))
            else:
                fm = parse_frontmatter(fm_lines)
                for key in REQUIRED:
                    if key not in fm:
                        errors.append((rel, f"frontmatter is missing '{key}'"))
                for key in ("created", "updated"):
                    value = fm.get(key)
                    if key in fm and (not isinstance(value, str) or not DATE_RE.match(value)):
                        errors.append((rel, f"'{key}' is not a YYYY-MM-DD date: {value}"))
                kind = fm.get("type")
                if "type" in fm and (not isinstance(kind, str) or kind not in TYPES):
                    errors.append((rel, f"unknown type '{kind}'"))
                tags = fm.get("tags")
                if isinstance(tags, list) and len(tags) > MAX_TAGS:
                    warnings.append((rel, f"{len(tags)} tags (the rule is {MAX_TAGS} at most)"))
                parts = rel.split("/")
                is_hub = (len(parts) == 3 and parts[0] == "10-Projects"
                          and parts[2][:-3] == parts[1])
                if is_hub:
                    status = fm.get("status")
                    if not isinstance(status, str) or status not in STATUSES:
                        errors.append((rel, f"project hub needs status in {sorted(STATUSES)}, found: {status!r}"))

        if in_templates:
            continue
        for match in LINK_RE.finditer(strip_code(text)):
            raw = match.group(1)
            target = link_target(raw)
            if not target:
                continue                         # [[#heading]] points at the same note
            link_count += 1
            if target.startswith("../") or target.startswith("./"):
                errors.append((rel, f"relative-path link [[{raw}]]: use the note name only"))
                continue
            hits = resolve(target)
            if not hits:
                errors.append((rel, f"broken link [[{raw}]]"))
            else:
                if len(hits) > 1 and "/" not in target:
                    warnings.append((rel, f"ambiguous link [[{raw}]] matches {len(hits)} files"))
                for hit in hits:
                    if hit != rel:
                        incoming[hit].add(rel)

    orphans = []
    for rel in notes:
        name = os.path.basename(rel)
        if name.startswith("_") or rel.startswith(ORPHAN_SKIP_PREFIXES):
            continue
        if "/" not in rel and rel.lower() in ROOT_DOCS:
            continue
        if not incoming.get(rel):
            orphans.append(rel)

    for rel in files:
        if not rel.lower().endswith(SECRET_SCAN_EXT):
            continue
        full = os.path.join(vault, rel)
        try:
            if os.path.getsize(full) > SECRET_SCAN_MAX_BYTES:
                continue
            lines = read_text(full).split("\n")
        except OSError:
            continue
        for number, line in enumerate(lines, 1):
            for kind, pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    errors.append((rel, f"possible secret on line {number}: {kind}"))

    folders = defaultdict(int)
    for rel in notes:
        folders[rel.split("/")[0] if "/" in rel else "(root)"] += 1

    return {
        "vault": os.path.abspath(vault),
        "notes": len(notes),
        "notes_checked": checked,
        "links": link_count,
        "notes_by_folder": dict(sorted(folders.items())),
        "errors": [{"file": f, "problem": p} for f, p in errors],
        "warnings": [{"file": f, "problem": p} for f, p in warnings],
        "orphans": sorted(orphans),
    }


def print_report(result, limit):
    print(f"Vault: {result['vault']}")
    print(f"Notes: {result['notes']} ({result['notes_checked']} checked for frontmatter), "
          f"links: {result['links']}")
    for label, key in (("ERRORS", "errors"), ("WARNINGS", "warnings")):
        items = result[key]
        print(f"\n{label}: {len(items)}")
        for entry in items[:limit]:
            print(f"  {entry['file']}: {entry['problem']}")
        if len(items) > limit:
            print(f"  ... and {len(items) - limit} more (use --limit or --json)")
    orphans = result["orphans"]
    print(f"\nORPHANS (nothing links to them): {len(orphans)}")
    for rel in orphans[:limit]:
        print(f"  {rel}")
    if len(orphans) > limit:
        print(f"  ... and {len(orphans) - limit} more")
    verdict = "PASS" if not result["errors"] else "FAIL"
    print(f"\n{verdict}: {len(result['errors'])} errors, {len(result['warnings'])} warnings, "
          f"{len(orphans)} orphans")


def main():
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    parser = argparse.ArgumentParser(description="Read-only health check for a Markdown vault.")
    parser.add_argument("vault", nargs="?", default=here, help="vault folder (default: this repo)")
    parser.add_argument("--json", action="store_true", help="print the full result as JSON")
    parser.add_argument("--strict", action="store_true", help="exit 1 on warnings too")
    parser.add_argument("--limit", type=int, default=40, help="items to list per section")
    args = parser.parse_args()

    if not os.path.isdir(args.vault):
        print(f"not a folder: {args.vault}", file=sys.stderr)
        return 2
    result = check(args.vault)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print_report(result, args.limit)
    failed = bool(result["errors"]) or (args.strict and bool(result["warnings"]))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
