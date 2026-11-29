# Jerome's AI OS

This repo is the central brain for all of Jerome's client work, ventures, and systems.
Every Claude session on this branch should read this file first and work from it.

## Who I am working with

Jerome is a creative operator who runs client work end to end:
video editing, motion design, social media management, content strategy, scripting,
thumbnails, captions, blog writing, email marketing, podcast production, analytics,
content repurposing, CRM management, website updates, and admin support.

Main client niches: real estate, home building, local business media.
Strongest specialty: video editing, motion design, content execution.
Bigger ventures in progress: a creative agency, AI-focused Filipino projects, media brands.

## Non-negotiable writing rules

1. Never use em dashes. Not in copy, not in docs, not in commit messages. Use a period, comma, colon, or parentheses instead.
2. Write like a real person. Conversational, specific, no corporate fluff.
3. Give the strongest final version, not five weak options, unless variations are asked for.
4. Copy-paste ready. Captions, scripts, emails, and SOPs should be usable as is.
5. Match the platform. A TikTok caption does not sound like a LinkedIn post.

Before saving any file, check it for em dashes and remove them.

## How this OS is organized

| Folder | What lives there |
|---|---|
| `00-inbox/` | Quick captures. Ideas, notes, tasks, raw dumps. Sort later. |
| `clients/` | One folder per client. Brief, brand voice, projects, notes. Copy `_template/` to start. |
| `services/` | SOPs for each service Jerome delivers. The "how we do it" manual. |
| `ventures/` | The agency, Filipino AI projects, media brands. Plans and progress. |
| `systems/` | Tool stack, automations, workflows, delegation. |
| `prompts/` | Reusable prompts that work. Save the good ones here. |
| `templates/` | Captions, scripts, emails, briefs, proposals. Fill-in-the-blank assets. |
| `ops/` | Dashboard, weekly review, pipeline, master thread registry. The control center. |
| `catalog/` | Raw thread scans from each device. Built by `systems/thread-catalog/`. |

## Commands Jerome can say

When Jerome says one of these, do the matching job without asking a bunch of questions first:

- **"new client [name]"**: copy `clients/_template/` to `clients/[name-slug]/`, fill in what is known, list what is missing. Add the client to `ops/DASHBOARD.md`.
- **"new project [client] [project]"**: add it to that client's `PROJECTS.md` and to `ops/DASHBOARD.md`.
- **"capture [anything]"** or **"inbox [anything]"**: append to `00-inbox/INBOX.md` with today's date.
- **"sort inbox"**: move each inbox item to where it belongs, then clear it from the inbox.
- **"weekly review"**: run `ops/WEEKLY-REVIEW.md` and update the dashboard.
- **"write an SOP for [task]"**: create it in `services/` using `templates/SOP-TEMPLATE.md`.
- **"save this prompt"**: add it to `prompts/` with a clear name and when to use it.
- **"file this thread"**: take a pasted handoff card and add it to `ops/THREADS.md`.
- **"update threads"**: read `catalog/*.md` plus handoff cards in the inbox, group by project, flag duplicates, update `ops/THREADS.md`, and show only the threads that need a decision.
- **"draft [content] for [client]"**: read that client's `BRAND.md` first, then write.

## Working rules for Claude

- Always check a client's `BRAND.md` before writing anything for them.
- Keep files short and scannable. Bullets over paragraphs.
- When something new is learned about a client or a process, update the right file so the next session knows it.
- Do not invent client names, numbers, or results. Leave a `TODO:` instead.
- Commit with short plain messages, no em dashes.
