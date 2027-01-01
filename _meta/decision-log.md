---
created: 2027-01-01
updated: 2027-01-01
type: area
tags: [meta, decision]
---

# Decision log

Decisions about the vault itself: conventions, structure, automation. Project decisions go in the project hub.

One line per decision, newest last. Say what changed and why, so the next person or agent does not undo it.

- 2027-01-01: Archive by status flag, never by moving folders. Moving breaks links and forces tools to recreate files.
- 2027-01-01: Scheduled jobs never delete and never move folders. They write an audit and the owner acts on it.
- 2027-01-01: Project hubs are named after their folder, never `index.md`, so a link to the project name always resolves to one file.
