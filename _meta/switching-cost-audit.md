---
created: 2027-01-01
updated: 2027-01-01
type: resource
tags: [meta, worksheet]
---

# Switching-cost audit

A worksheet for one question: if you had to change AI providers next month, what would come with you?

Run it once when you set up, and again whenever you add a connector or a scheduled job. It takes about 20 minutes.

## How to fill it in

List every part of your setup in one of three layers. For each part, answer four questions.

- **Depends on:** which vendor, login or product has to exist for this part to work?
- **Plain-text copy:** is there a copy you own in a format any tool can read?
- **Proven:** has a second tool actually used it, or is portability an assumption?
- **Cost to move:** an honest estimate in hours, plus anything you would lose outright.

Mark "Proven" as yes only when you have done it. "It is just Markdown" is an assumption until another tool has read and written the files.

## Layer 1: notes

| Part | Depends on | Plain-text copy | Proven | Cost to move |
|---|---|---|---|---|
| Notes | | | | |
| Version history | | | | |
| Search index | | | | |

## Layer 2: procedures

| Part | Depends on | Plain-text copy | Proven | Cost to move |
|---|---|---|---|---|
| Operating manual (`AGENTS.md`) | | | | |
| Job prompts | | | | |
| Skills or reusable instructions | | | | |
| The runner that starts jobs | | | | |

## Layer 3: integrations

| Part | Depends on | Plain-text copy | Proven | Cost to move |
|---|---|---|---|---|
| Email access | | | | |
| Calendar access | | | | |
| Login that unattended jobs use | | | | |
| Capture inbox (where sessions leave notes) | | | | |
| Alerts when a job fails | | | | |

## Reading the result

Count the rows where "Depends on" names a single vendor and "Proven" is no. Those rows are your switching cost. In most setups they sit in layer 3.

Then decide, row by row, whether to accept the dependency, add a second path, or move the part into plain text. Accepting it is a fine answer when you have written it down.

## Example: the vault this starter came from, January 2027

| Part | Depends on | Proven | Cost to move |
|---|---|---|---|
| More than 970 Markdown files | Nothing. Git repo the owner controls | Yes. A second vendor's agent has written to it, and an earlier import brought in 376 conversations from another provider | An afternoon |
| Search index | A local embedding model on a home server | Yes. The embedding model was swapped once already | None |
| 8 job prompts | Plain text, written with one vendor's tool names | No. Never run on another engine | Hours per prompt |
| Runner | One command names the vendor's CLI | No | An hour, untested |
| Email, calendar and spreadsheet access | One vendor's login. 3 of the 8 jobs need it | No | Days. New connectors, new auth |
| Login for unattended jobs | One vendor. Expires about every 30 days | No | Lapsed twice. Jobs stopped for 5 days, then 8 |
| Capture inbox | One vendor's hosted page, plus a plain-file fallback | Partly. The file fallback has been used by a second agent | An hour |

The notes and the search index would move without loss. The integrations would not, and the only outages so far came from that layer.
