Link healer. Run once a week.

STEP 1. Find path-prefixed links.
Search every `.md` file in the vault, outside `.git/`, `.obsidian/` and `_meta/templates/`, for wiki-links that contain a relative path: `[[../...]]` or `[[../../...]]`.

For each one, work out the intended note name: the last path segment, or the parent folder's name when the last segment is `index` or `_index`. Keep any `|alias` and `#heading` that follows. Inside a Markdown table an alias separator is written `\|`. Keep that escape.

STEP 2. Rewrite when there is exactly one match.
If the name matches exactly one note or one project folder in the vault, rewrite the link in place to the name-only form: `[[../50-People/Sam-Example|Sam]]` becomes `[[Sam-Example|Sam]]`.

If the name matches more than one note, or none, do not change it. Record the file, the line, the link and your recommendation in the audit note.

STEP 3. Find orphan notes.
List notes that no other note links to and whose `created` date is more than 14 days ago. Skip `60-Daily-Notes/`, `_meta/`, `40-Archive/` and any file whose name starts with `_`.

Read the most recent earlier `_meta/audits/*-link-healer.md`. An orphan that was already listed there is carried: report carried orphans as one line with a count and the names. Give detail only for new orphans: the file, its age, and whether to link it from a project hub, link it from an area, or archive it.

STEP 4. Audit note and final message, as described above. The audit note lists links rewritten (count and files), links left for the owner, new orphans, and carried orphans.

Do not delete or move an orphan. Report it.
