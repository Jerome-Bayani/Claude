#!/usr/bin/env python3
"""
Thread Catalog: find chat threads on this machine and list them in one file.

Usage (run from the repo root):
  python3 systems/thread-catalog/catalog_threads.py --device macbook
  python3 systems/thread-catalog/catalog_threads.py --device desktop \
      --chatgpt ~/Downloads/chatgpt-export/conversations.json \
      --claude  ~/Downloads/claude-export/conversations.json

Sources it reads:
  - ChatGPT data export (conversations.json)     with --chatgpt
  - Claude.ai data export (conversations.json)   with --claude
  - Claude Code sessions in ~/.claude/projects    automatic
  - Codex sessions in ~/.codex/sessions (T3 Code) automatic

Output:
  catalog/raw/<device>.csv   every thread found, machine readable
  catalog/<device>.md        the same list, readable, newest first

Only reads files. Never changes or deletes anything in your chat tools.
"""
import argparse
import csv
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

SNIPPET_LEN = 140
FIELDS = ["tool", "device", "title", "updated", "created", "messages", "location", "first_message"]


def clean(text, n=SNIPPET_LEN):
    if not text:
        return ""
    text = re.sub(r"\s+", " ", str(text)).strip()
    return text if len(text) <= n else text[: n - 3] + "..."


def fmt_epoch(ts):
    try:
        return datetime.fromtimestamp(float(ts), tz=timezone.utc).strftime("%Y-%m-%d %H:%M")
    except (TypeError, ValueError, OSError):
        return ""


def fmt_iso(ts):
    if not ts:
        return ""
    try:
        return datetime.fromisoformat(str(ts).replace("Z", "+00:00")).strftime("%Y-%m-%d %H:%M")
    except ValueError:
        return str(ts)[:16]


def text_from_content(content):
    """Pull plain text out of the many message shapes these tools use."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for c in content:
            if isinstance(c, str):
                parts.append(c)
            elif isinstance(c, dict) and c.get("type") in (None, "text", "input_text", "output_text"):
                parts.append(c.get("text", ""))
        return " ".join(p for p in parts if p)
    if isinstance(content, dict):
        if "parts" in content:
            return text_from_content(content["parts"])
        return content.get("text", "")
    return ""


# ---------- ChatGPT export ----------
def read_chatgpt(path, device):
    rows = []
    data = json.loads(Path(path).expanduser().read_text(encoding="utf-8"))
    for conv in data:
        msgs = []
        for node in (conv.get("mapping") or {}).values():
            m = (node or {}).get("message")
            if not m:
                continue
            role = (m.get("author") or {}).get("role")
            txt = text_from_content(m.get("content"))
            if role in ("user", "assistant") and txt.strip():
                msgs.append((m.get("create_time") or 0, role, txt))
        msgs.sort(key=lambda x: x[0] or 0)
        first_user = next((t for _, r, t in msgs if r == "user"), "")
        cid = conv.get("conversation_id") or conv.get("id") or ""
        rows.append({
            "tool": "ChatGPT",
            "device": device,
            "title": conv.get("title") or "(untitled)",
            "updated": fmt_epoch(conv.get("update_time")),
            "created": fmt_epoch(conv.get("create_time")),
            "messages": len(msgs),
            "location": f"https://chatgpt.com/c/{cid}" if cid else "",
            "first_message": clean(first_user),
        })
    return rows


# ---------- Claude.ai export ----------
def read_claude_export(path, device):
    rows = []
    data = json.loads(Path(path).expanduser().read_text(encoding="utf-8"))
    for conv in data:
        msgs = conv.get("chat_messages") or []
        first_user = ""
        for m in msgs:
            if m.get("sender") == "human":
                first_user = m.get("text") or text_from_content(m.get("content"))
                break
        uid = conv.get("uuid", "")
        rows.append({
            "tool": "Claude",
            "device": device,
            "title": conv.get("name") or "(untitled)",
            "updated": fmt_iso(conv.get("updated_at")),
            "created": fmt_iso(conv.get("created_at")),
            "messages": len(msgs),
            "location": f"https://claude.ai/chat/{uid}" if uid else "",
            "first_message": clean(first_user),
        })
    return rows


# ---------- JSONL sessions (Claude Code, Codex / T3 Code) ----------
def read_jsonl_session(file, tool, device):
    first_user, title, cwd = "", "", ""
    first_ts, last_ts, count = "", "", 0
    try:
        with open(file, encoding="utf-8", errors="ignore") as fh:
            for line in fh:
                try:
                    ev = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if not isinstance(ev, dict):
                    continue
                ts = ev.get("timestamp") or ""
                if ts:
                    first_ts = first_ts or ts
                    last_ts = ts
                cwd = cwd or ev.get("cwd") or (ev.get("payload") or {}).get("cwd") or ""
                if ev.get("type") == "summary" and ev.get("summary"):
                    title = title or ev["summary"]
                # Claude Code shape
                msg = ev.get("message")
                role = None
                if isinstance(msg, dict):
                    role = msg.get("role")
                    content = msg.get("content")
                # Codex shape
                elif isinstance(ev.get("payload"), dict) and ev["payload"].get("type") == "message":
                    role = ev["payload"].get("role")
                    content = ev["payload"].get("content")
                if role in ("user", "assistant"):
                    txt = text_from_content(content)
                    # skip tool results and system injected text
                    if not txt.strip() or txt.lstrip().startswith("<"):
                        continue
                    count += 1
                    if role == "user" and not first_user:
                        first_user = txt
    except OSError:
        return None
    if count == 0:
        return None
    project = Path(cwd).name if cwd else ""
    return {
        "tool": tool,
        "device": device,
        "title": clean(title or first_user, 80) or "(untitled)",
        "updated": fmt_iso(last_ts),
        "created": fmt_iso(first_ts),
        "messages": count,
        "location": f"{cwd or file.parent} (session {file.stem[-8:]})" if project else str(file),
        "first_message": clean(first_user),
    }


def read_jsonl_dir(root, tool, device):
    root = Path(root).expanduser()
    if not root.exists():
        return []
    rows = []
    for f in root.rglob("*.jsonl"):
        r = read_jsonl_session(f, tool, device)
        if r:
            rows.append(r)
    return rows


# ---------- output ----------
def write_outputs(rows, device, out_dir):
    out_dir = Path(out_dir)
    (out_dir / "raw").mkdir(parents=True, exist_ok=True)
    rows.sort(key=lambda r: r["updated"] or "", reverse=True)

    csv_path = out_dir / "raw" / f"{device}.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

    md_path = out_dir / f"{device}.md"
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    by_tool = {}
    for r in rows:
        by_tool.setdefault(r["tool"], []).append(r)
    lines = [f"# Thread catalog: {device}", "", f"Scanned {now}. {len(rows)} threads found.", ""]
    lines.append("| Tool | Threads | Most recent |")
    lines.append("|---|---|---|")
    for tool, items in by_tool.items():
        lines.append(f"| {tool} | {len(items)} | {items[0]['updated']} |")
    lines.append("")
    for tool, items in by_tool.items():
        lines += [f"## {tool}", "", "| Updated | Title | Msgs | Opening message | Where |", "|---|---|---|---|---|"]
        for r in items:
            cells = [r["updated"], r["title"], str(r["messages"]), r["first_message"], r["location"]]
            lines.append("| " + " | ".join(c.replace("|", "/") for c in cells) + " |")
        lines.append("")
    md_path.write_text("\n".join(lines), encoding="utf-8")
    return csv_path, md_path


def main():
    p = argparse.ArgumentParser(description="Catalog chat threads on this machine.")
    p.add_argument("--device", required=True, help="Name for this machine, like macbook or desktop")
    p.add_argument("--chatgpt", help="Path to ChatGPT export conversations.json")
    p.add_argument("--claude", help="Path to Claude.ai export conversations.json")
    p.add_argument("--claude-code-dir", default="~/.claude/projects")
    p.add_argument("--codex-dir", default="~/.codex/sessions")
    p.add_argument("--out", default="catalog")
    a = p.parse_args()

    device = re.sub(r"[^a-z0-9-]+", "-", a.device.lower()).strip("-")
    rows = []
    sources = [
        ("ChatGPT export", lambda: read_chatgpt(a.chatgpt, device) if a.chatgpt else []),
        ("Claude export", lambda: read_claude_export(a.claude, device) if a.claude else []),
        ("Claude Code", lambda: read_jsonl_dir(a.claude_code_dir, "Claude Code", device)),
        ("Codex / T3 Code", lambda: read_jsonl_dir(a.codex_dir, "Codex / T3 Code", device)),
    ]
    for name, fn in sources:
        try:
            found = fn()
            print(f"  {name}: {len(found)} threads")
            rows += found
        except Exception as e:  # keep going if one source is broken
            print(f"  {name}: skipped ({e})")

    csv_path, md_path = write_outputs(rows, device, a.out)
    print(f"\nDone. {len(rows)} threads.\n  {md_path}\n  {csv_path}")
    print("Antigravity and anything else: use the handoff prompt in systems/thread-catalog/HANDOFF-PROMPT.md")


if __name__ == "__main__":
    main()
