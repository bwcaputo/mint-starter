# Level 2: let an AI read your notes

There are three ways to do this, easiest first. Each one works with more than one AI company. You can use one today and a different one next month, because the notes stay in your folder either way.

| Way | Setup | The AI can | Good for |
|---|---|---|---|
| A. Attach notes to a chat | None | Read what you attach | Trying it today, with any chat app |
| B. Point an agent at the folder | 15 minutes, in a terminal | Read and write the whole folder, following your rules | Daily use |
| C. Connect a desktop chat app | 30 minutes | Search, read and write from inside the chat app | People who live in one chat app |

Whichever way you choose, the text of any note the AI reads is sent to the company that runs it. Give it what the task needs. `_meta/privacy-rules.md` lists what should never be in the notes in the first place.

## A. Attach notes to a chat

1. Open the AI chat app you already use.
2. Attach the notes that matter for your question. A project note and this week's daily notes are usually enough. They are in your vault folder, and each one is a small text file.
3. Ask your question.
4. Before you close the chat, ask: "Write a short drop of what we decided, using this format," and attach `_meta/session-capture/README.md`. Save what it gives you as a new file in `_meta/session-capture/drops/`.

Step 4 is the part people skip. It is how today's conversation gets into your notes instead of staying inside one company's chat history.

## B. Point an agent at the folder

An agent is an AI tool that can open a folder on your computer and read and change the files in it. Claude Code, OpenAI's Codex and Google's Gemini CLI all work this way, and all three are started from a terminal.

1. Install one of them, following its own instructions.
2. Open a terminal in your vault folder and start the tool.
3. Paste this first:

   > Read AGENTS.md and _meta/operating-instructions.md. Ask me five questions about my current work, one at a time. Then create one project hub, the people notes it needs, and today's daily note, using the templates. Show me each file path when you finish.

The file `AGENTS.md` is the manual. It tells the agent when to read, when to write, how to name things and what never goes in. Codex reads it on its own. Claude Code reaches it through the one-line `CLAUDE.md`. Gemini CLI looks for a file named `GEMINI.md` instead, so add `AGENTS.md` to `context.fileName` in its settings file, `~/.gemini/settings.json`, once. You maintain one set of rules and every tool follows the same ones.

To switch tools, start a different one in the same folder. Nothing else changes.

## C. Connect a desktop chat app

Desktop chat apps can reach the folder through a standard connection called MCP. The steps and config examples are in [`mcp/README.md`](../mcp/README.md). Obsidian has to be open for this one to work.

## Check your work

After an AI has been writing to your notes for a week, run the checker from the vault folder:

```
python3 tools/vault_check.py
```

It lists notes with missing fields, links that point at nothing, and anything that looks like a password or key. It changes nothing.

When you want the notes kept current without you asking, go to [`automation/README.md`](../automation/README.md).
