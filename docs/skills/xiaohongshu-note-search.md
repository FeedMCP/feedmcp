---
title: "Xiaohongshu note search Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Xiaohongshu note search Agent Skill: use it when the user wants Xiaohongshu (RED) notes for a keyword. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/xiaohongshu-note-search/"
---
# Xiaohongshu note search (Agent Skill)

FeedMCP's Xiaohongshu note search Agent Skill: use it when the user wants Xiaohongshu (RED) notes for a keyword. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free.

## Typical requests

- Search Xiaohongshu for popular "camping gear" notes
- Which Xiaohongshu notes mention this product?
- Find hit notes on this topic

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`xiaohongshu.notes.search`](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu note search | $0.04 |
| [`xiaohongshu.notes.get`](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu note | $0.03 |

## Steps

1. Search with the keyword and the sort the user wants (general, latest or most liked).
2. Open the top notes for full text and images if needed.
3. Summarize common angles, titles and covers that perform.

## Install

- SKILL.md: [/.well-known/agent-skills/xiaohongshu-note-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/xiaohongshu-note-search/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Xiaohongshu note search skill?

Save https://feedmcp.com/.well-known/agent-skills/xiaohongshu-note-search/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/xiaohongshu-note-search/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/xiaohongshu-note-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/xiaohongshu-note-search/](https://feedmcp.com/skills/xiaohongshu-note-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
