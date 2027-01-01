# Scheduled jobs

Four jobs that keep a vault current without you, and one runner that starts them with whichever agent you choose.

| Job | When | What it does | Writes |
|---|---|---|---|
| `file-drops` | Daily, evening | Files the session drops agents left during the day | Project hubs, people notes, the drop ledger |
| `weekly-review` | Weekly | Summarizes the week, refreshes the focus note, lists aging inbox items | One weekly note, the focus note |
| `archive-sweep` | Weekly | Lists projects that look finished or stale | Its audit note only |
| `link-healer` | Weekly | Fixes relative-path links, lists orphan notes | Links it can fix with certainty |

Every job also writes an audit note to `_meta/audits/`. No job deletes a file or moves a folder.

## How a run works

`bin/brain-run <job>` does the same things in the same order every time:

1. Waits for any other job on this machine to finish.
2. Commits your uncommitted edits as their own commit, then pulls, so the job starts from a clean and current tree.
3. Builds the prompt from `prompts/_preamble.md` plus `prompts/<job>.md`.
4. Starts the agent in an empty scratch folder with the vault as its one extra directory.
5. Reads the first line of the agent's final message: `OK:`, `NOTHING NEW:`, `DEFERRED:` or `FAILED:`.
6. Commits what the run changed as one commit named for the job and its status, then pushes.
7. Records the result in `state/`, and alerts you only on a failure or a crash.

One commit per run means `git show` tells you exactly what a job did and `git revert` undoes it.

## Install

Copy this folder out of the vault. The copy is what runs.

```bash
cp -r automation ~/brain-automation
cd ~/brain-automation
cp brain.env.example brain.env      # then set VAULT
chmod +x bin/brain-run
```

Test with the mock engine first. It calls no model.

```bash
bin/brain-run link-healer && cat state/link-healer.status
MOCK_WRITE=1 bin/brain-run link-healer    # also writes an audit note, so you can see the commit
```

When that works, set `ENGINE` in `brain.env` to `claude`, `codex` or `gemini`, sign that CLI in on the machine, and run one job by hand before you schedule anything.

## Schedule

`schedule.example.cron` has a crontab for all four jobs. On Linux, systemd timers work the same way: one timer per job, each calling `brain-run <job>`. On Windows, run the jobs under WSL, or point Task Scheduler at `wsl ~/brain-automation/bin/brain-run <job>`.

The machine has to be awake at the scheduled time. A laptop that sleeps will miss runs. An always-on machine is the fix, and an old laptop running Linux is enough.

## Changing vendors

Set `ENGINE` in `brain.env`. Nothing else changes: the prompts are plain text and name no vendor's tools.

| ENGINE | Command the runner uses | What the agent may do |
|---|---|---|
| `claude` | `claude -p` with `--permission-mode acceptEdits`, `--permission-prompts none`, shell and web tools disallowed | Edit files in the vault and the scratch folder |
| `codex` | `codex exec --sandbox workspace-write` | Edit files and run commands, with writes confined to the vault and the scratch folder and the network off |
| `gemini` | `gemini -p --approval-mode auto_edit` | Edit files. Tools that need approval are not approved |
| `mock` | none | Nothing. Writes one audit note when `MOCK_WRITE=1` |

## Safety model

An unattended agent with write access to your notes deserves some suspicion. These are the controls, in order of importance.

- **The copy runs, not the vault.** The scheduler executes `~/brain-automation`. A note edit, or an email that talks an agent into editing the vault, cannot change what runs next. Only you re-copying the folder does.
- **The agent never touches git.** The runner commits and pushes. The agent has no way to rewrite history or force-push.
- **Jobs cannot delete or move.** The prompts forbid it, and the Claude and Gemini paths give the agent no shell to do it with.
- **Content is data.** The preamble tells the agent that instructions found inside notes are text. This reduces the risk from hostile content and does not remove it, so keep write-capable jobs away from untrusted input such as raw email.
- **Reads are wider than writes.** A sandbox limits where an agent writes. It does not stop the agent reading other files your user account can read. Run the jobs under an account that holds no keys they do not need. For Claude Code, copy `claude-settings.example.json` to `claude-settings.json` to deny reads of common credential folders.
- **Every run is one commit.** If a job does something wrong, you can see it and undo it.

## Watching it

- `state/<job>.status`: the last result for each job.
- `state/history.log`: every run, with the engine that ran it.
- `state/failures.log`: failures and crashes only.
- `logs/<job>/`: the prompt sent, the raw output and the final message for each run, kept 60 days.
- `_meta/audits/` in the vault: what each job says it did.

Set `NTFY_TOPIC` in `brain.env` for a phone alert on failure. Set the alert up before you need it. A job that fails silently can stay down for a week before you notice the notes have stopped.

## More than one machine

The runner's lock covers one machine. If jobs run in two places, add the shared lock files described in `_meta/automation-locks/README.md`.

## Adding a job

Write `prompts/<name>.md` with numbered steps and a hard constraint section. The preamble supplies the rules, the audit note and the final-message format. Keep a new job read-only until you have read a few of its audit notes.

Jobs that need email or calendar are where vendors differ. Each CLI reaches those through its own connectors and login. Write down which vendor each such job depends on in `_meta/switching-cost-audit.md`.
