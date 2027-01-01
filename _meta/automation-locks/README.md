---
created: 2027-01-01
updated: 2027-01-01
type: resource
tags: [meta, automation]
---

# Running one job at a time

Use one scheduler and one copy of the runner per vault. The [runner](../../automation/bin/brain-run) uses a lock in its local state folder. A second job using the same copy waits for the first. It cannot see edits in your editor, a second runner or a job on another machine.

## Advanced setup with more than one machine

Shared locking across machines is experimental and unimplemented. Keep one machine responsible for scheduled writes. You can still read notes from other machines.

Before enabling multiple writers, test a separate coordination mechanism with a disposable vault. Check that overlapping jobs, lost connections and long runs never produce two writers. A fixed 15-minute expiry is shorter than the runner's default 40-minute time limit. A stale marker by itself cannot tell you that a job stopped.
