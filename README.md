# Mint Starter

**Keep your notes in one place and pick up where you left off in a new AI chat.**

I started with ChatGPT and planned to switch to Claude. I ended up using both for different things. When a chat got too long, I had to start over and explain my work again.

So I started keeping the parts I wanted to remember in plain text files on my computer. That folder grew into what I call Mint, my second brain. Having my own files also meant I could try a different assistant without waiting days or weeks to get my data back.

I use [Obsidian](https://obsidian.md) to organize the files. You can use another notes app that saves plain text or organize them yourself. This free kit includes a simplified version of my folders, templates and instructions, along with four optional routines.

## Try it with two chats

Use the [sample project](10-Projects/Example-Project/Example-Project.md) and two fresh chats. You can try ChatGPT and Claude, or use the same app twice. No installation required.

1. Copy the sample project into a text file on your computer. Paste the same text into your first chat.
2. Write “I've decided to review this project on Wednesday at 2 pm. Write one sentence for the decisions log using only that decision.”
3. Check the answer. Paste it under **Decisions log** in your own copy of the note, add today's date and save it.
4. Give the updated note to a fresh chat. Ask “What day and time did I choose for the project review?”

You should get **Wednesday at 2 pm**. The second chat has what it needs because you saved the decision in the note. You can do the same with open questions, deadlines and next steps.

## Get your own copy

Choose **Code → Download ZIP** and unzip the folder. If you see **Use this template**, you can also create a **private** copy on GitHub. Keep your own notes out of the public starter.

Start with the notes. Add the other parts when you need them.

| Guide | What you'll do | What you need |
| --- | --- | --- |
| [1. Set up your notes](docs/level-1-notes-only.md) | Create a daily note and link your first project to a person | Obsidian or a text editor |
| [2. Add an AI assistant](docs/level-2-add-an-ai.md) | Share a note by hand or give an assistant access to your folder | A chat app to start |
| [3. Schedule routines](automation/README.md) **(experimental)** | Try a weekly review, session filing, archive suggestions or link repair | A terminal and a machine that stays awake |

**Before adding real notes**, read the [privacy rules](_meta/privacy-rules.md). Cloud assistants receive the text you share with them. Keep your working copy private, back it up and share only what the task needs.

## What I can take with me

![The connections between my 970+ notes, with names hidden](docs/images/second-brain-graph.png)

This is my own collection of notes. The starter contains examples.

- **Notes.** Claude reads and updates mine daily. In October 2026, OpenAI's Codex read and updated notes in the same folder.
- **Instructions.** I keep the rules and prompts in text files. Each assistant needs to know where to find them. Check its first edit.
- **Connections.** Three of my eight routines need access to email, a calendar or a spreadsheet. When my Claude login expired in December, all eight stopped for eight days.

Use the [switching worksheet](_meta/switching-cost-audit.md) to record what you've tried, what depends on a particular service and what you'd need to set up again. This starter leaves out my personal connections and search index.

<details>
<summary><strong>What's in the kit</strong></summary>

| Part | Where to look |
| --- | --- |
| Notes | Seven numbered folders from `00-Inbox` to `60-Daily-Notes` |
| Shared rules | [Agent manual](AGENTS.md), [filing instructions](_meta/operating-instructions.md) and [privacy rules](_meta/privacy-rules.md) |
| Templates | [Daily notes, projects, people, meetings, decisions and inbox items](_meta/templates/) |
| Session summaries | [How to file decisions and next steps](_meta/session-capture/README.md) |
| Quality checks | [Read-only checker](tools/vault_check.py) for broken links, missing fields, filenames and some key or token patterns |
| Desktop connections | [Optional MCP setup](mcp/README.md) for supported apps |
| Experimental automation | [Four job prompts and their runner](automation/README.md) |

</details>

<details>
<summary><strong>Quick start from a terminal</strong></summary>

1. Open your private copy in a terminal. Back it up before letting an agent edit it.
2. Set up your preferred tool using the [agent guide](docs/level-2-add-an-ai.md#b-let-an-agent-edit-the-folder). Check that it can read [AGENTS.md](AGENTS.md).
3. Try this prompt.

   > Read AGENTS.md and _meta/operating-instructions.md. Ask me five questions about my current work, one at a time. Propose a project note, any people notes it needs and today's daily note. Wait for my approval before writing. Then show me each file path.

4. Run `python3 tools/vault_check.py` from the folder. On Windows you can also use `py tools/vault_check.py`.

</details>

## What I've tested

My own vault uses the filing rules, templates and session summaries. The [checker](tools/vault_check.py) has run on the starter and my own notes. Run its regression tests with `python3 -m unittest discover -s tools`.

The starter's automation runner is a separate, simplified version. Its tests use a mock engine and a local stand-in for an AI tool. **No live AI job has run through this version.** Review one run on a disposable copy before scheduling a job. See the [automation guide](automation/README.md) for the limits.

[Frequently asked questions](docs/faq.md) cover cost, privacy, backups, Windows and phones.

## Credits and license

The folder layout follows Tiago Forte's PARA method. Desktop connections use Markus Pfundstein's [mcp-obsidian](https://github.com/MarkusPfundstein/mcp-obsidian) and the Obsidian Local REST API plugin. The shared manual follows the AGENTS.md convention.

[MIT License](LICENSE).
