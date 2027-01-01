# Questions

## Do I need to know how to code?

No for Level 1, and no for the first way in Level 2. Pointing an agent at the folder needs a terminal. Scheduled routines need a terminal and a scheduler.

## What does it cost?

This kit is free. Obsidian is free to download and use, and its paid add-ons are optional. Level 1 needs no AI subscription. After that you use whatever AI tool you already pay for.

## Does the AI company see my notes?

It sees the notes you give it. When an AI reads a note, that text is sent to the company that runs the AI.

Keeping notes as your own files does not hide them from the tool you choose. It changes who decides. You pick which tool reads which notes, you can see every change it makes, and you can move to another tool without asking anyone for your data.

For notes no company should see, the option is an AI model that runs on your own computer. That is beyond this kit.

## Why not use the memory built into my AI app?

Use both if you like. Built-in memory is convenient, and it belongs to that product. This folder belongs to you. You can read it, back it up, see what changed and when, and hand the same notes to a different tool.

## Am I locked into Obsidian?

No. The notes are Markdown, which is plain text with a few symbols for headings and links. Any text editor opens them. Obsidian is a good viewer for them and nothing more is required of it.

## What should never go in?

Passwords and keys, government ID and bank numbers, home addresses, medical details. The full list and a simple test for everything else are in `_meta/privacy-rules.md`. The checker in `tools/` also flags text that looks like a key.

## Should my copy be public?

No. This starter is public because it has no notes in it. Your copy holds your work, so keep its repository private, or keep it off GitHub entirely.

## Does it work on Windows?

Levels 1 and 2 work the same on Windows, Mac and Linux. The scheduled-job runner is a bash script, so on Windows it runs under WSL.

## Can I use it on my phone?

Obsidian has phone apps. Getting the same folder onto your phone needs a sync method, and this kit does not set one up.

## What if an AI writes something wrong into my notes?

If the folder is in git, every change is recorded and can be undone. That is the main reason to turn on version control in step 3 of the README. The scheduled runner makes one commit per run for the same reason.

## Is there support?

No. This is one person's working setup with the personal notes removed. It is MIT licensed, so change anything.
