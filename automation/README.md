# Level 3. Optional scheduled routines

**Experimental.** This starter has four example jobs. The runner has been tested with the mock engine and a local stand-in for an AI command. No live AI job has run through this version. Try it on disposable notes before giving it access to your working copy.

| Job | When | What it does |
| --- | --- | --- |
| [file-drops](prompts/file-drops.md) | Evening | Files decisions and actions from saved session summaries |
| [weekly-review](prompts/weekly-review.md) | Weekly | Writes a review, updates active focus and lists aging inbox items |
| [archive-sweep](prompts/archive-sweep.md) | Weekly | Lists projects to consider archiving in its audit note |
| [link-healer](prompts/link-healer.md) | Weekly | Repairs unambiguous relative links and lists orphan notes |

## Start with a local test

Use Bash on Linux, macOS or Windows Subsystem for Linux (WSL). Run these commands **from the root of a fresh copy** of the starter. Choose a new destination if `~/brain-automation` already exists. Keep the runner outside the notes folder.

```bash
cp -r automation ~/brain-automation
cd ~/brain-automation
cp brain.env.example brain.env
chmod +x bin/brain-run
```

Set `VAULT` in `brain.env` to the absolute path of your disposable notes folder. Leave `ENGINE=mock` and `AUTO_PUSH=0`. Try a run.

```bash
bin/brain-run archive-sweep
cat state/archive-sweep.status
```

Look for `OK` and a mock result. The mock writes local logs and status files outside the vault. It skips model calls, Git and phone alerts. To test a write, run `MOCK_WRITE=1 bin/brain-run archive-sweep`. That creates a dated mock note in `_meta/audits/`. Review and remove or commit the test note yourself before trying a real job in a Git vault.

## Try one job by hand

1. Back up the test folder. If you use Git, give this vault its own repository and start with a clean working tree. Save and commit pending work first.
2. Install and sign in to one of the tools below. Install `jq` for Claude Code or Gemini CLI. Check the options supported by your installed version.
3. Set `ENGINE` in `brain.env`. Start with `bin/brain-run archive-sweep`. Its prompt asks for an audit note only.
4. Read `state/archive-sweep.status`, the dated note in `_meta/audits/` and the changes in the vault. For a new Git commit, review `git show` in the vault. Check the results before trying another job.

| ENGINE | Command the runner requests |
| --- | --- |
| `claude` | `claude -p` with automatic edit approval, no interactive permission prompts and shell and web tools disallowed |
| `codex` | `codex exec` with the workspace-write sandbox |
| `gemini` | `gemini -p` with automatic edit approval |

Each tool needs its own sign-in, file access and configuration. When switching, repeat the manual test and check the output. Record any connections that depend on a particular company in the [switching worksheet](../_meta/switching-cost-audit.md).

## What happens to your edits

- **Before a real job**, the runner checks for unfinished edits in the vault's Git repository. It defers if it finds any, or if the vault is a subfolder of a larger repository. It never pulls or rebases for you.
- **On success**, the runner checks for a nonempty `_meta/audits/YYYY-MM-DD-{job}.md`. A same-day retry may reuse that note. In a Git vault, it commits changes locally by default. Without Git, the files change in place and you need your own backup.
- **On a failed, crashed or deferred job**, the runner leaves partial edits for review without committing or pushing them. Inspect the status, files and `git status` before retrying. Resolve any incomplete changes yourself.
- **Optional push.** Set `AUTO_PUSH=1` only for a dedicated private repository. A successful job with changes can push when the same branch already exists on `origin` and matches the starting commit. If the branches differ, the runner leaves edits for review. If a push fails after a commit, the commit stays local. Sync manually before resuming.

The lock coordinates jobs using the same runner copy. Other apps can still edit the folder. Keep one scheduler per vault, pause other automatic Git sync and avoid editing during runs. A successful commit can include any changes made while the job runs. See [advanced scheduling limits](../_meta/automation-locks/README.md) before considering a second machine.

## Schedule and monitor

Use [the example schedule](schedule.example.cron) with cron or configure a timer for each job. On Windows run the scheduler inside WSL. Keep the machine awake and make sure the scheduler can find the same commands and settings that worked by hand.

- `state/<job>.status` shows the last result. Check this even after a zero exit code. A deferred job exits successfully without completing the work.
- `state/history.log` records every result. `state/failures.log` lists failures and crashes.
- `logs/<job>/` holds prompts, output and final messages. The runner prunes logs older than 60 days on subsequent runs. Keep these files private.
- `_meta/audits/` records what the agent reports. Compare it with the actual edits.

Phone alerts are optional. Setting `NTFY_TOPIC` sends failure details to that topic on ntfy.sh for real jobs. Leave it blank if you want to keep those details local.

## Limits and testing

The [shared instructions](prompts/_preamble.md) tell agents to treat note content as data, avoid deletions and folder moves, and leave Git to the runner. These are instructions. Each tool's permissions determine what it can actually access. Give it only the files it needs. The [example Claude settings](claude-settings.example.json) can be copied to `claude-settings.json` beside `brain.env`.

To test the runner from the kit's root, run `bash automation/tests/runner.sh`. The test uses temporary notes, a local command that simulates an agent and a local Git repository as the destination. It checks pending edits, unsuccessful jobs, missing audits, local commits and opt-in pushes.

To add a job, create `prompts/<job-name>.md` with numbered steps, a list of allowed changes and a stopping point. Start by asking it to write a report only.
