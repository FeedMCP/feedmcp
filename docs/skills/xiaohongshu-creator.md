---
title: "Xiaohongshu creator Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Xiaohongshu creator Agent Skill: use it when the user wants a Xiaohongshu creator's profile, notes, or to find creators by keyword. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/xiaohongshu-creator/"
---
# Xiaohongshu creator (Agent Skill)

FeedMCP's Xiaohongshu creator Agent Skill: use it when the user wants a Xiaohongshu creator's profile, notes, or to find creators by keyword. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free.

## Typical requests

- Show this Xiaohongshu creator's profile and recent notes
- Find fitness creators on Xiaohongshu
- Which of this creator's notes performed best?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`xiaohongshu.users.search`](https://feedmcp.com/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu account search | $0.03 |
| [`xiaohongshu.users.get`](https://feedmcp.com/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu creator profile | $0.03 |
| [`xiaohongshu.users.notes.list`](https://feedmcp.com/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu creator notes | $0.03 |

## Steps

1. Search by keyword if you have no profile link.
2. Fetch the profile, then the notes list.
3. Rank notes by likes and saves to find the best ones.

## Try it without code

[Free online tool →](https://feedmcp.com/tools/xiaohongshu-creator-notes-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## Install

- SKILL.md: [/.well-known/agent-skills/xiaohongshu-creator/SKILL.md](https://feedmcp.com/.well-known/agent-skills/xiaohongshu-creator/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Xiaohongshu creator skill?

Save https://feedmcp.com/.well-known/agent-skills/xiaohongshu-creator/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/xiaohongshu-creator/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/xiaohongshu-creator/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/xiaohongshu-creator/](https://feedmcp.com/skills/xiaohongshu-creator/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
