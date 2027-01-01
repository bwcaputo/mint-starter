# Level 2. Pick up where you left off

Start with two chats and one project note. You can try this in the same app or switch from ChatGPT to Claude.

When you share a note with a cloud AI service, that service receives its contents. Share only what the task needs. Read [the privacy rules](../_meta/privacy-rules.md) before using real notes.

## A. Try it in two chats

1. In your copy of the kit, open `10-Projects/Example-Project/Example-Project.md`. Attach the file or paste the text into the first chat.
2. Try this example.

   > I've decided to review this project on Wednesday at 2 pm. Write one sentence for the decisions log using only that decision.

3. Review the answer. Paste it under **Decisions log** in the project note, add today's date and save the file.
4. Start a fresh chat. Attach or paste the updated note and ask, “What day and time did I choose for the project review?”

The answer should be Wednesday at 2 pm. You can use the same steps to carry a decision or a next step from your own project into another conversation.

**Optional.** If a chat covers several projects, you can save a short summary called a [drop](../_meta/session-capture/README.md). File each item in the relevant note by hand or set up the `file-drops` job in Level 3. Saving a drop alone leaves your project notes unchanged.

## B. Let an agent edit the folder

An agent can read and change files you give it access to. Back up your notes first.

1. Install and sign in to Claude Code, OpenAI's Codex or Google's Gemini CLI. Follow the tool's setup instructions.
2. Open a terminal in your notes folder and start the tool.
3. Try this prompt.

   > Read AGENTS.md and _meta/operating-instructions.md. Check my active focus and today's note. Summarize my current project and suggest one next step. Show me the change you'd make and wait for my approval before editing.

[AGENTS.md](../AGENTS.md) holds the shared rules. Codex reads it directly. Claude Code uses [CLAUDE.md](../CLAUDE.md) to find it. Gemini CLI looks for `GEMINI.md` by default. Add `AGENTS.md` to `context.fileName` in `~/.gemini/settings.json` if you want Gemini CLI to load the same rules.

When switching agents, set up the new tool's sign-in and file permissions. Open the same folder, check that it can read your rules and review its first edit.

## C. Connect a desktop chat app

Some desktop apps can use a connection called MCP to search and edit your notes. Follow the [setup guide](../mcp/README.md) for a supported app. Keep Obsidian open while using this connection.

## Check your work

If you use Python, run the checker from the notes folder.

```
python3 tools/vault_check.py
```

It reports missing fields, broken links and some text that looks like a key or token. It leaves your files unchanged.

For optional scheduled tasks, see [Level 3 (experimental)](../automation/README.md).
