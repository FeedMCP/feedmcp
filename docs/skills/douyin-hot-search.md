---
title: "Douyin hot search Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Douyin hot search Agent Skill: use it when the user asks what is trending on Douyin. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/douyin-hot-search/"
---
# Douyin hot search (Agent Skill)

FeedMCP's Douyin hot search Agent Skill: use it when the user asks what is trending on Douyin. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free.

## Typical requests

- What is in Douyin's top 10 trending right now?
- What is hot on Douyin today?
- Where does this topic rank on Douyin's trending list?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.trends.list`](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin trending list | $0.003 |
| [`douyin.index.trends.list`](https://feedmcp.com/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin live topics | $0.003 |

## Steps

1. Fetch the live trending list.
2. Return the ranked topics with heat values, and match any topic the user asked about.

## Try it without code

[Free online tool →](https://feedmcp.com/tools/hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## Install

- SKILL.md: [/.well-known/agent-skills/douyin-hot-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/douyin-hot-search/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Douyin hot search skill?

Save https://feedmcp.com/.well-known/agent-skills/douyin-hot-search/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/douyin-hot-search/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/douyin-hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/douyin-hot-search/](https://feedmcp.com/skills/douyin-hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
