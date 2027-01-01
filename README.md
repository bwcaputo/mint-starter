# mint-starter

**Own your notes. Plug any AI into them.**

This is a starter kit for a second brain: a folder of plain text notes that you own, organized so an AI assistant can read them and keep them current. The notes don't live inside any AI company's product. You can try a different assistant, or use two at once, without asking anyone for your data back.

![A link graph of more than 970 notes](docs/images/second-brain-graph.png)

That picture is my own second brain, which I call Mint, drawn from its real links with the names hidden. It looks like a brain. Underneath, it is text files in folders.

## Why I built it

An AI chat can only hold so much at once. When a conversation got long I had to start a new one, and the new one knew nothing about my work. So I started keeping what mattered in one place any AI could read.

It fixed a second problem too. Trying another company's AI tools used to mean requesting my own data back from the first one, and that took days, sometimes weeks.

AI companies are businesses, and I expect the cost of switching between them to go up. Keeping my notes in my own files is how I stay free to move.

## Pick your level

| Level | What you get | What you need | Time | Guide |
|---|---|---|---|---|
| 1. Notes only | An organized notes folder any AI can read later | Obsidian, which is free | 15 minutes | [docs/level-1-notes-only.md](docs/level-1-notes-only.md) |
| 2. Add an AI | An assistant that reads your notes and follows your rules | Any AI chat app, or an agent tool | 15 to 30 minutes | [docs/level-2-add-an-ai.md](docs/level-2-add-an-ai.md) |
| 3. Routines | Scheduled jobs that keep the notes current | A terminal and a machine that stays on | An afternoon | [automation/README.md](automation/README.md) |

Start at Level 1 even if you plan to go further. No coding is needed until Level 2, and only for one of its three options.

## What is in the box

| Part | Where | What it does |
|---|---|---|
| Folder structure | `00-Inbox/` to `60-Daily-Notes/` | Homes for inbox, projects, areas, resources, archive, people and daily notes |
| Operating manual | `AGENTS.md` | Tells any AI agent when to read, when to write, how to name and link files, and what never goes in |
| Conventions | `_meta/operating-instructions.md` | Required fields, naming, links, archiving by status flag |
| Privacy rule | `_meta/privacy-rules.md` | What never enters the notes, and the billboard test for everything else |
| Templates | `_meta/templates/` | Daily note, project hub, person, meeting, decision, inbox capture |
| Capture contract | `_meta/session-capture/` | A short "drop" any AI can leave at the end of a session, and a ledger of what got filed |
| Checker | `tools/vault_check.py` | Finds missing fields, bad filenames, broken links, orphan notes, and text that looks like a password or key. It changes nothing |
| Scheduled jobs | `automation/` | One runner that works with Claude Code, Codex or Gemini CLI, and four job prompts |
| Chat-app access | `mcp/` | Config examples for connecting the notes to desktop chat apps |
| Switching worksheet | `_meta/switching-cost-audit.md` | The check I ran on my own setup: what would move to another AI company and what would not |

## How it stays portable

A setup like this has three layers, and they do not move the same way.

1. **Notes.** Plain text files in a folder you control. Any AI can read them. This layer moves in an afternoon.
2. **Instructions.** The rules and prompts that tell an AI how to maintain the notes. They are text files too, so they move, with some rewording per tool.
3. **Connections.** Email, calendar, the scheduler, the sign-in. These belong to whichever company runs them. This layer is where the cost of switching sits.

This kit covers layers 1 and 2 and leaves layer 3 out on purpose. When you add connections of your own, write down which company each one depends on. The worksheet walks through it.

## Quick start for people comfortable with a terminal

1. Click **Use this template** and make your copy private. Clone it.
2. Open the folder as a vault in [Obsidian](https://obsidian.md).
3. Turn on version control: the Obsidian Git community plugin on a timer, or plain `git`.
4. Start `claude`, `codex` or `gemini` inside the folder. Codex loads `AGENTS.md` directly, and Claude Code loads it through `CLAUDE.md`. Gemini CLI looks for `GEMINI.md` instead, so add `AGENTS.md` to `context.fileName` in `~/.gemini/settings.json` first.
5. Paste the first-run prompt:

   > Read AGENTS.md and _meta/operating-instructions.md. Ask me five questions about my current work, one at a time. Then create one project hub, the people notes it needs, and today's daily note, using the templates. Show me each file path when you finish.

6. Run `python3 tools/vault_check.py`.

## The rules, short version

- Every note carries `created`, `updated`, `type` and `tags`. Project hubs add `status`.
- Filenames have no spaces. Daily notes are `YYYY-MM-DD.md`.
- Links use the note name only: `[[Sam-Example]]`.
- Daily notes are append-only.
- Archive by setting `status: archived`. Folders stay where they are, so links keep working.
- Unattended jobs write an audit note on every run and never delete anything.
- Secrets, account numbers, home addresses and medical details never go in. When unsure, use the billboard test in `_meta/privacy-rules.md`.

## What is not here

- **Email and calendar connections.** Those are the company-specific layer. Add them yourself and record the dependency in the worksheet.
- **A sync service.** Git is the sync.
- **A search index.** Obsidian's search and your agent's file search cover a new vault. I run a local index over mine, which is a separate project.

## What has been tested

- The folder rules, operating manual, privacy rule, lock protocol and drop contract come from a vault in daily use since May 2026.
- `tools/vault_check.py` passes on this repo, catches every defect in two deliberately broken test vaults, and has been run over that vault (more than 970 notes, about 16,000 links).
- The runner is a simplified version of the one that operates my vault. In mine the agent commits its own work. Here the runner commits, so the agent needs no git access. That version is tested with the `mock` engine: commit and push, the lock, and every status path.
- No real job has run through this runner yet. The Claude Code, Codex and Gemini CLI commands use each tool's headless flags as of Claude Code 2.1.358, codex-cli 0.180.0 and gemini-cli 0.74.1. Run one job by hand and read its commit before you schedule anything.

## Questions

[docs/faq.md](docs/faq.md) covers cost, privacy, Windows, phones and whether you are locked into Obsidian.

## Credits

The folder layout follows Tiago Forte's PARA method. Desktop chat access uses Markus Pfundstein's mcp-obsidian and the Obsidian Local REST API plugin. The shared rules file follows the AGENTS.md convention.

## License

MIT. See `LICENSE`.
