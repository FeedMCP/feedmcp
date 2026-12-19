---
title: "Xiaohongshu keyword index Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Xiaohongshu keyword index Agent Skill: use it when the user wants keyword popularity data from Xiaohongshu's creator marketplace (Pugongying). Claude, Codex, Cursor and other agents call 4 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/xiaohongshu-keyword-index/"
---
# Xiaohongshu keyword index (Agent Skill)

FeedMCP's Xiaohongshu keyword index Agent Skill: use it when the user wants keyword popularity data from Xiaohongshu's creator marketplace (Pugongying). Claude, Codex, Cursor and other agents call 4 endpoints step by step. Failed calls are free.

## Typical requests

- How popular is this keyword on Xiaohongshu?
- Show the search trend of this term on Xiaohongshu
- What related hot terms exist on Xiaohongshu?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`xiaohongshu.pgy.keywords.metrics`](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY keyword overview | $0.06 |
| [`xiaohongshu.pgy.keywords.history`](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY keyword daily index | $0.06 |
| [`xiaohongshu.pgy.keywords.related`](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY related keywords | $0.06 |
| [`xiaohongshu.pgy.notes.trending`](https://feedmcp.com/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY trending notes | $0.06 |

## Steps

1. Fetch current metrics for the keyword.
2. Fetch history to see the trend.
3. List related keywords and trending notes for content ideas.

## Install

- SKILL.md: [/.well-known/agent-skills/xiaohongshu-keyword-index/SKILL.md](https://feedmcp.com/.well-known/agent-skills/xiaohongshu-keyword-index/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Xiaohongshu keyword index skill?

Save https://feedmcp.com/.well-known/agent-skills/xiaohongshu-keyword-index/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/xiaohongshu-keyword-index/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/xiaohongshu-keyword-index/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/xiaohongshu-keyword-index/](https://feedmcp.com/skills/xiaohongshu-keyword-index/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
