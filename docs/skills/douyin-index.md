---
title: "Douyin index Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Douyin index Agent Skill: use it when the user wants Douyin search interest, related terms or audience data for a keyword. Claude, Codex, Cursor and other agents call 6 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/douyin-index/"
---
# Douyin index (Agent Skill)

FeedMCP's Douyin index Agent Skill: use it when the user wants Douyin search interest, related terms or audience data for a keyword. Claude, Codex, Cursor and other agents call 6 endpoints step by step. Failed calls are free.

## Typical requests

- Show the Douyin index trend for "camping"
- What age and region are people searching this term?
- Show this creator's data on Douyin's analytics index

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.index.keywords.history`](https://feedmcp.com/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin keyword index | $0.01 |
| [`douyin.index.keywords.related`](https://feedmcp.com/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin related keywords | $0.003 |
| [`douyin.index.keywords.audience.get`](https://feedmcp.com/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin keyword audience | $0.003 |
| [`douyin.index.trends.list`](https://feedmcp.com/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin live topics | $0.003 |
| [`douyin.index.creators.metrics`](https://feedmcp.com/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin creator core figures | $0.003 |
| [`douyin.index.creators.audience.get`](https://feedmcp.com/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin creator audience (Ocean Engine) | $0.003 |

## Steps

1. Fetch keyword history for the trend.
2. Add related terms and audience profile.
3. Explain peaks and who is searching.

## Install

- SKILL.md: [/.well-known/agent-skills/douyin-index/SKILL.md](https://feedmcp.com/.well-known/agent-skills/douyin-index/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Douyin index skill?

Save https://feedmcp.com/.well-known/agent-skills/douyin-index/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/douyin-index/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/douyin-index/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/douyin-index/](https://feedmcp.com/skills/douyin-index/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
