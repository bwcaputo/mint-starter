---
created: 2027-01-01
updated: 2027-01-01
type: area
tags: [meta, operating]
---

# Operating instructions

How this vault is organized and how new content gets filed. People and agents follow the same rules.

## Folders

`00-Inbox/` holds raw captures awaiting triage, named `YYYY-MM-DD-slug.md`. Goal: empty within 7 days.

`10-Projects/` holds active work with a deliverable and an end. Each project gets its own folder and one hub note named after the folder: `10-Projects/Kitchen-Remodel/Kitchen-Remodel.md`.

`20-Areas/` holds ongoing responsibilities with no finish line: career, health, finances, a role you hold.

`30-Resources/` holds reference material you pull from: frameworks, tooling notes, reading lists, prompts.

`40-Archive/` holds dormant material. See "Archiving" below before moving anything.

`50-People/` holds one note per person, `First-Last.md`.

`60-Daily-Notes/` holds one note per day, `YYYY-MM-DD.md`. Append-only.

`_meta/` holds the rules, templates, audits, locks and capture files that keep the rest working.

## Filenames

No spaces and no special characters. Use letters, digits, hyphens, underscores and dots.

- Notes: `kebab-case.md`.
- People: `First-Last.md`.
- Project hubs: `{Folder-Name}.md`, inside the folder of the same name. Never `index.md`, because every folder would have one and links to it would collide.
- Time-bound notes: ISO date first, `2027-01-15-vendor-call.md`.

## Frontmatter

Every note starts with:

```yaml
---
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: project | person | resource | inbox | daily | area
tags: [low-cardinality, max-four]
status: active | on-hold | shipped | archived   # project hubs only
---
```

Update `updated` when the body changes in substance. Don't bump it for typo fixes.

Project `status` lives on the project hub. Other project notes inherit it. Session summaries use a separate filing status of `new` or `filed`.

When a newer note replaces an older one, keep the old text and add `superseded_by: "[[New-Note]]"` to the old note.

## Tags

Tags are searchable categories. They should not repeat the folder structure. Four at most per note. The current list is in `tag-taxonomy.md`. Add to an existing tag before inventing a new one.

## Links

Link by note name: `[[Sam-Example]]`. Use `[[Sam-Example|Sam]]` only when the name reads badly in a sentence.

Never link by relative path. `[[../50-People/Sam-Example]]` looks fine and resolves to nothing.

Every project hub links to at least one person. Every person links to at least one project. Every note inside a project folder links to its hub.

## Where a new item goes

1. Tied to an active project? `10-Projects/{Project}/`.
2. About a person? `50-People/First-Last.md`, created or appended.
3. A recurring theme with no deadline? `20-Areas/`.
4. Reference material? `30-Resources/`.
5. A log of today's session? Append to `60-Daily-Notes/{today}.md`.
6. Unclear? `00-Inbox/{today}-slug.md`, and triage within 7 days.

## Archiving

Archive a project by changing its hub, not by moving its folder:

```yaml
status: archived
archived: YYYY-MM-DD
archived_reason: one line on why it stopped being active
```

Add a dated line to the hub body. Leave the folder in `10-Projects/`. Links keep resolving, boards that read `status` update on their own, and no tool has to recreate files to "move" them.

Use `40-Archive/` for loose material that never belonged to a project.

## Unattended writers

Scheduled jobs follow four rules.

1. **One writer at a time.** Use one scheduler and one copy of the runner per vault. Its local lock coordinates jobs that share that copy.
2. **Check the result.** Each completed job needs `_meta/audits/YYYY-MM-DD-{job}.md`. Check the runner's status log for failed and deferred runs.
3. **Jobs never delete and never move folders.** They list candidates. The owner decides.
4. **Jobs are idempotent.** Running one twice leaves the vault in the same state as running it once.

## What never goes in

See `privacy-rules.md`.
