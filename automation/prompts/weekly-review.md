Weekly review. Run once a week, after the last working day.

STEP 1. Read the week.
Read the daily notes in `60-Daily-Notes/` for the seven days ending today. Read `_meta/active-focus.md`. Read the hub of every project with `status: active` in `10-Projects/`.

STEP 2. Write the weekly note.
Create `60-Daily-Notes/weekly/{ISO year}-W{ISO week}.md` (for example `2027-W03.md`) with `type: daily` and `tags: [weekly]`. Sections:

- `## What moved`: one line per project that changed this week, with the change.
- `## Decisions`: every decision logged in the daily notes or hubs this week, with its date and a link to the project.
- `## People`: who appeared in the daily notes, as links.
- `## Open loops`: actions that were due this week and are still unchecked.
- `## Quiet projects`: active projects with no update in 14 days or more.

Use only what the notes say. Mark anything you infer with `> Inferred:`.

STEP 3. Refresh the focus note.
In `_meta/active-focus.md`, replace the content under `## This week` with up to three priorities for the coming week, drawn from open loops and upcoming deliverables. Replace that one section in place. Never stack a second dated block under it. Leave the other sections alone unless a listed project no longer has `status: active`, in which case remove its line.

STEP 4. Inbox aging.
List every file in `00-Inbox/` (other than `_about.md`) whose `created` date is more than 7 days ago. For each, propose a destination in the audit note. Do not move anything.

STEP 5. Audit note and final message, as described above.
