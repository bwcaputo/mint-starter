Archive sweep. Run once a week. This job is read-only apart from its audit note.

STEP 1. Read every project hub.
A hub is the note named after its folder: `10-Projects/{Project}/{Project}.md`. Read the frontmatter and the most recent dated line of each one.

STEP 2. Test each hub against three triggers. Compare date strings. A hub is a candidate when at least one is true:

- T1. `status` is `shipped`.
- T2. Frontmatter has a `deadline` field and that date is more than 14 days before today.
- T3. `updated` is more than 30 days before today and `status` is `active`.

Skip any hub whose `status` is already `archived`.

STEP 3. Write the audit note.
For each candidate give the project, which triggers fired, the date of its last update, and one recommendation: archive it, bump it (the owner confirms it is still live and updates the hub), or put it on hold.

Read the most recent earlier `_meta/audits/*-archive-sweep.md`. List candidates that already appeared there as one line of names marked carried. Give detail only for new candidates.

STEP 4. Final message, as described above.

Hard constraint: do not change any hub. Do not set a status. Do not move, rename or create any folder. The only file this job writes is its audit note. Archiving happens when the owner names the projects.
