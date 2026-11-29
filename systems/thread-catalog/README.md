# Thread Catalog System

Problem: chat threads are scattered across Claude, ChatGPT, T3 Code, and Antigravity, on a MacBook and a desktop. No one place says what exists, what it is for, or where it stands.

Fix: this repo is the hub. Both machines feed into it. One file (`ops/THREADS.md`) shows everything.

```
MacBook  ─┐                                 ┌─> catalog/macbook.md   (raw list)
          ├─> scan script + handoff cards ──┼─> catalog/desktop.md   (raw list)
Desktop  ─┘                                 └─> ops/THREADS.md       (master registry)
```

## One time setup (do this on each machine)

1. **Clone this repo**
   ```
   git clone https://github.com/jerome-bayani/claude.git ai-os
   cd ai-os
   git checkout ccr-cadab363-cfa989
   ```
2. **Request your exports** (they arrive by email, can take a few hours)
   - ChatGPT: Settings > Data controls > Export data
   - Claude: Settings > Privacy > Export data
   - You only need to do this on one machine, since these are account wide, not device wide.
3. **Unzip the exports** somewhere like `~/Downloads/`.

## Run the scan

On the MacBook:
```
python3 systems/thread-catalog/catalog_threads.py --device macbook \
  --chatgpt ~/Downloads/chatgpt-export/conversations.json \
  --claude  ~/Downloads/claude-export/conversations.json
```

On the desktop (Claude Code and T3 Code sessions are stored per machine, so scan both):
```
python3 systems/thread-catalog/catalog_threads.py --device desktop
```

Then save and sync:
```
git add catalog && git commit -m "Scan threads" && git push
```

## What gets picked up automatically

| Tool | How | Per account or per device |
|---|---|---|
| ChatGPT | Data export file | Account (scan once) |
| Claude (app and web) | Data export file | Account (scan once) |
| Claude Code | Reads `~/.claude/projects` | Device (scan each machine) |
| T3 Code | Reads Codex sessions in `~/.codex/sessions` | Device (scan each machine) |
| Antigravity | Not automatic yet. Use the handoff prompt. | Device |

If T3 Code is running Claude under the hood, those threads show up under Claude Code.

## For threads the script can't read

Open the thread, paste the prompt from `HANDOFF-PROMPT.md`, copy the card it gives you, and drop it into `00-inbox/INBOX.md`. Do this for the threads you actually care about, not all of them.

## Turn raw scans into the master list

Open a Claude session on this repo and say **"update threads"**. Claude will:
1. Read `catalog/*.md` and any handoff cards in the inbox
2. Group threads by project or client
3. Mark duplicates (same topic started in two tools)
4. Add each thread to `ops/THREADS.md` as Active, Parked, Done, or Dead
5. Show you only the ones that need a decision from you

## Keep it clean going forward

- **Name threads when you start them.** First message: `[CLIENT or PROJECT] short task`. Example: `[Smith Homes] March reel scripts`.
- **One project, one main thread.** If you switch tools, paste the last handoff card into the new thread as the opening message.
- **Close threads on purpose.** When you finish, run the handoff prompt and file the card.
- **Rescan every Friday** as part of the weekly review.

## Privacy
- The scan only reads files. It never edits or deletes anything in your chat apps.
- The catalog keeps titles and a short opening snippet, not full conversations.
- Your exports stay on your machine. Don't commit the raw export zips to this repo.
