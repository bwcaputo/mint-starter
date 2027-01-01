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

Count the rows where "Depends on" names a single vendor and "Proven" is no. Those rows show where a switch still needs testing. Add up the estimated time separately and flag anything you would lose.

Then decide, row by row, whether to accept the dependency, add a second path, or move the part into plain text. Accepting it is a fine answer when you have written it down.

## Example from my own notes, January 2027

| Part | What I've tried | What I still need to check |
| --- | --- | --- |
| 970+ plain text notes | Claude and Codex have both read and updated notes in the same folder. | How long it would take to switch the whole setup. |
| Search | I run it on a server at home. | Whether another assistant can use it the way I need. |
| Eight scheduled routines | I've only run them on Claude. | Which prompts and settings another tool would need. |
| Email, calendar and spreadsheet access | Three routines need these connections through my Claude login. | How to reconnect each service with another assistant. |
| Sign-in | All eight routines stopped for about five days in November and eight days in December when my login expired. | How to detect a lapse and restore service sooner. |

These are my own routines. The starter includes four experimental examples.
