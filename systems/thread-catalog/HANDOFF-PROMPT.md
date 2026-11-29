# Handoff Prompt

Paste this into any chat thread, in any tool (Claude, ChatGPT, T3 Code, Antigravity, anything).
It makes the thread summarize itself in one standard format.
Copy the answer into `00-inbox/INBOX.md` or paste it to Claude here and say "file this thread".

---

```
Summarize this entire conversation as a handoff card so I can catalog it. Use exactly this format, plain text, no em dashes:

THREAD CARD
Title: (short name for this thread, 3 to 6 words)
Tool: (which app this is)
Device: (leave blank, I will fill in)
Started: (date if you know it)
Project / client: (what this is for)
Type: (client work / venture / system / learning / personal / random)
Goal: (what I was trying to get done, one sentence)
Status: (not started / in progress / blocked / done / abandoned)
What got done:
- (bullet list of finished outputs, decisions, files created)
Still open:
- (what is unfinished)
Next step: (the single next action)
Key context to keep:
- (facts, preferences, decisions, links, file names a new chat would need to continue this)
Worth keeping: (yes / no, and why in a few words)
```

---

## Tips
- For coding tools (T3 Code, Antigravity, Claude Code), add: "Also list the repo or folder path and any branch name."
- For very long threads, ask for the card twice if the first one misses things.
- If "Worth keeping" is no, just log it as abandoned. No need to save the details.
