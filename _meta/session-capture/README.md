---
created: 2027-01-01
updated: 2027-01-01
type: resource
tags: [meta, drop, automation]
---

# Session capture: drops

How things said in a chat reach the vault.

Scheduled jobs cannot read your chat history, and each vendor keeps that history in its own format. So capture runs the other way: the session writes a short file before it ends. That file is a drop. Any agent that can write a text file can leave one, which is what makes capture work across vendors.

## When to leave a drop

Before the final reply of any session that decided something, involved a person, moved a project, created an action or found a reference worth keeping. Skip trivial exchanges.

## Format

One file per session in `_meta/session-capture/drops/`, named `YYYY-MM-DD-short-slug.md`:

```markdown
---
created: 2027-01-15
updated: 2027-01-15
type: inbox
tags: [drop]
status: new
source: codex
session_title: Vendor call prep
---

## Summary
Two lines on what the session did.

## Items
- decision | Going with the fixed-fee proposal. | Example-Project
- person | Sam Example now owns the budget review. | Sam-Example
- action | Send the revised scope by Friday. | Example-Project
- reference | Pricing benchmark article, link in the project hub. | 30-Resources
```

Each item is one line: `type | what happened | where it belongs`. Types are `decision`, `action`, `person`, `project`, `reference` and `fact`. Keep it to eight items. The destination is a hint, so a note name or a folder is enough.

`source` names the tool that wrote the drop. `status` is `new` until the filing job processes it, then `filed`.

## Filing

The `file-drops` job in `automation/prompts/` reads every drop with `status: new`, checks each item against what the vault already holds, writes the new ones to the right notes, and sets the drop to `filed`. It records each drop in `filed-drops.md`, which is the source of truth for what has been processed.

You can also file a summary by hand. Copy each item into the relevant note, mark the summary `status: filed` and add a line to the ledger. A new chat only sees what you share with it.

## Limits

A session that never leaves a drop leaves nothing to file. The instruction in `AGENTS.md` is what makes it routine. Put the same instruction in any tool-specific settings your agents read.
