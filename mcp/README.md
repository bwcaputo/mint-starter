# Connecting a chat app through MCP

The agent CLIs read the vault as files and need none of this. Use MCP when you want a desktop chat app, or any other MCP client, to search and write the vault.

## How it fits together

Obsidian runs the Local REST API community plugin, which serves the open vault on your own machine. [mcp-obsidian](https://github.com/MarkusPfundstein/mcp-obsidian) is a small MCP server that talks to that plugin. Your AI client starts mcp-obsidian and gets tools to list, search, read and edit notes.

## Setup

1. In Obsidian: Settings, Community plugins, install and enable **Local REST API**. Copy the API key from the plugin's settings.
2. Install [uv](https://docs.astral.sh/uv/), which provides the `uvx` command the examples use.
3. Add the server to your client using the matching example in this folder. Replace `YOUR_KEY_HERE` with the key from step 1.
4. Restart the client and ask it to list the files in your vault.

| Client | Where the config goes | Example |
|---|---|---|
| Claude Desktop | `claude_desktop_config.json` | `claude-desktop.example.json` |
| Claude Code | one command | `claude mcp add obsidian -e OBSIDIAN_API_KEY=YOUR_KEY_HERE -- uvx mcp-obsidian` |
| Codex | `~/.codex/config.toml` | `codex.example.toml` |
| Gemini CLI | `~/.gemini/settings.json` | `gemini.example.json` |

## Known limits

- **Obsidian has to be open.** The plugin only serves while the app is running. A scheduled job that depends on MCP stops when you close the laptop. That is the reason the jobs in `automation/` read files directly.
- **The key is a secret.** It lives in your client's config. Never paste it into a note, and never commit a config file that contains it.
- **Defaults.** The plugin listens on `127.0.0.1`, port `27124`, over HTTPS with a self-signed certificate. mcp-obsidian assumes those values, so you only set `OBSIDIAN_HOST` or `OBSIDIAN_PORT` if you changed them.
- **One server, many clients.** Every client above can point at the same server at the same time, so the vault works the same way whichever model is asking.
