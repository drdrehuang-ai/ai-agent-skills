#!/usr/bin/env python3
"""Fetch the canonical Notion Skill and update only its GitHub backup.

Requires NOTION_TOKEN in the environment, with page-scoped read access.
Never outputs token. Any missing content or unsupported block type fails closed.
"""
import json
import os
from pathlib import Path
import sys
import urllib.request

PAGE_ID = "431edb2a848a81469e94c27dd4ca694f"
ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "skills/self-check-validation/SKILL.md"
API = "https://api.notion.com/v1"
VERSION = "2022-06-28"
REQUIRED = [
    "Purpose and triggers", "Workflow",
    "Mandatory Release Gate (Fail = Block Release)",
    "Risk modes", "Token efficiency", "Completion and examples"
]

def get(path, token):
    req = urllib.request.Request(
        API + path,
        headers={
            "Authorization": "Bearer " + token,
            "Notion-Version": VERSION,
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=25) as response:
        return json.load(response)

def rich_text(items):
    output = []
    for item in items:
        if item.get("type") not in ("text", "mention", "equation"):
            raise ValueError("Unsupported Notion rich text type")
        if item["type"] == "text":
            val = item.get("plain_text", item.get("text", {}).get("content", ""))
            link = item.get("href") or (item.get("text", {}).get("link") or {}).get("url")
            output.append(f"[{val}]({link})" if link else val)
        elif item["type"] == "mention":
            mention = item.get("mention") or {}
            page_id = (mention.get("page") or {}).get("id", "").replace("-", "")
            if page_id == "431edb2a848a812cbc43fca77cb3a41b":
                output.append("[Agent Operating Guide](https://app.notion.com/p/431edb2a848a812cbc43fca77cb3a41b)")
            elif item.get("href"):
                label = item.get("plain_text", "Reference")
                output.append(f"[{label}]({item['href']})")
            elif item.get("plain_text") and item["plain_text"] != "Untitled":
                output.append(item["plain_text"])
            else:
                raise ValueError("Unresolved Notion mention; manual review required")
        else:
            output.append(item.get("plain_text", ""))
    return "".join(output)

def convert(block):
    typ = block["type"]
    data = block.get(typ) or {}
    if block.get("has_children"):
        raise ValueError("Unsupported nested blocks, manual review required")
    if typ in ("heading_1", "heading_2", "heading_3"):
        return "#" * int(typ[-1]) + " " + rich_text(data.get("rich_text", []))
    if typ == "paragraph":
        return rich_text(data.get("rich_text", []))
    if typ == "bulleted_list_item":
        return "- " + rich_text(data.get("rich_text", []))
    if typ == "numbered_list_item":
        return "1. " + rich_text(data.get("rich_text", []))
    if typ == "divider":
        return "---"
    raise ValueError("Unsupported Notion block type: " + typ)

def main():
    token = os.environ.get("NOTION_TOKEN")
    if not token:
        raise RuntimeError("NOTION_TOKEN missing: synchronization stopped")
    blocks = []
    cursor = None
    while True:
        suffix = "?page_size=100" + ("&start_cursor=" + cursor if cursor else "")
        result = get(f"/blocks/{PAGE_ID}/children{suffix}", token)
        blocks.extend(result.get("results", []))
        if not result.get("has_more"):
            break
        cursor = result.get("next_cursor")
        if not cursor:
            raise ValueError("Notion pagination incomplete")
    if not blocks:
        raise ValueError("Notion page is empty")
    text = "\n\n".join(convert(b) for b in blocks)
    for value in REQUIRED:
        if value not in text:
            raise ValueError("Required source heading missing: " + value)
    if "Reference: Untitled" in text or "Agent Operating Guide](https://app.notion.com/p/431edb2a848a812cbc43fca77cb3a41b)" not in text:
        raise ValueError("Agent Operating Guide reference missing or corrupted")
    if "if any required test fails, is not run, or lacks valid evidence" not in text:
        raise ValueError("Mandatory release gate missing from Notion")
    front = ("---\nname: self-check-validation\ndescription: Risk-based pre-change checks, "
             "minimal implementation, evidence-backed tests, and mandatory fail-closed release gate.\n---\n\n"
             "# AI Self-Check & Validation — Risk-based Change Control v1.0\n\n"
             "> Source of truth: [Notion Self-Check & Validation](https://app.notion.com/431edb2a848a81469e94c27dd4ca694f).\n"
             "> This repository is a version-controlled backup for Coding Agents. "
             "When source and backup differ, stop release and reconcile with Notion.\n\n")
    DEST.write_text(front + text.rstrip() + "\n", encoding="utf-8")
    print("Notion Skill fetched and mandatory clauses checked")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("RELEASE BLOCKED: Notion synchronization failed: " + str(exc), file=sys.stderr)
        sys.exit(1)
