---
created: 2027-01-01
updated: 2027-01-01
type: resource
tags: [meta, audit]
---

# Audits

Every unattended run leaves one note here: `YYYY-MM-DD-{job}.md`. The vault's own record is how you know a job ran and what it touched.

## What an audit note holds

- What the job changed, with counts and file paths.
- What it found and left alone for the owner to decide.
- Items carried over from the last run, listed by name only. Repeating the full detail every week turns the report into noise.

## Retention

Jobs never delete anything, including their own old audit notes. Prune this folder by hand when it gets long. Git keeps the history either way.

## Checking that jobs are running

Look here, not at the scheduler. A scheduler can report success for a run that wrote nothing. A missing audit note for a day the job was due means the job did not do its work.
