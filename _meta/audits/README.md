---
created: 2027-01-01
updated: 2027-01-01
type: resource
tags: [meta, audit]
---

# Audits

A completed job needs a note for that day, named `YYYY-MM-DD-{job}.md`. The vault's own record is how you know a job ran and what it touched.

## What an audit note holds

- What the job changed, with counts and file paths.
- What it found and left alone for the owner to decide.
- Items carried over from the last run, listed by name only. Repeating the full detail every week turns the report into noise.

## Retention

The prompts tell jobs to leave old audits in place. Review them by hand when this folder gets long. Git preserves the versions you commit.

## Checking that jobs are running

Compare the audit with the runner's `state/history.log`. A skipped or failed run may have no audit. A repeat run on the same day may reuse the existing audit. Check the actual changes before relying on a report.
