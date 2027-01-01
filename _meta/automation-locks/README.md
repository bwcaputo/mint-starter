---
created: 2027-01-01
updated: 2027-01-01
type: resource
tags: [meta, automation]
---

# Lock protocol

How unattended jobs avoid writing over each other.

## One machine

The runner in `automation/bin/brain-run` holds a local file lock for the whole run. A second job waits for it. Nothing else is needed.

## More than one machine

Once jobs run in two places, such as a laptop and a home server, a local lock cannot see the other machine. Use lock files in this folder, shared through git.

Each job owns one file: `{job-name}.lock`. The file holds one line, either `started <UTC time>` or `done <UTC time>`.

1. **Check.** Pull, then read every other job's lock. A lock is active when its last line is `started` and that time is less than 15 minutes old.
2. **Wait.** If another job is active, sleep about a minute and check again. Give up after 30 minutes and end the run as `DEFERRED`. A skipped run costs less than a corrupted file.
3. **Claim.** Write `started <now>` to your own lock, commit and push. Other machines only see the lock after the push.
4. **Confirm.** Wait 15 seconds, pull, and re-read the locks. If another job claimed within the same 15 seconds, the earlier time wins. The loser writes `done` and returns to step 2.
5. **Release.** After the last write, overwrite your lock with `done <now>`, commit and push. Do this on any error too. Never end a run with your lock still in `started`.

A crashed job leaves a `started` line behind. After 15 minutes the next job treats it as stale and proceeds.

## Why the window is 15 minutes

The window has to be longer than a job's normal run time, or a live job gets mistaken for a dead one. Set it to about twice your slowest job.
