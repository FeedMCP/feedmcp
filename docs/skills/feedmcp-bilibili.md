---
title: "Bilibili data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Bilibili data Agent Skill: use it when the user needs public Bilibili data. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-bilibili/"
---
# Bilibili data (Agent Skill)

FeedMCP's Bilibili data Agent Skill: use it when the user needs public Bilibili data. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free.

## Typical requests

- Search Bilibili for reviews of this product
- This uploader's stats
- Comments on this video

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`bilibili.videos.get`](https://feedmcp.com/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili video | $0.003 |
| [`bilibili.videos.comments.list`](https://feedmcp.com/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili video comments | $0.003 |
| [`bilibili.users.get`](https://feedmcp.com/apis/bilibili/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili uploader profile | $0.003 |
| [`bilibili.users.videos.list`](https://feedmcp.com/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili uploader videos | $0.003 |
| [`bilibili.videos.search`](https://feedmcp.com/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili video search | $0.003 |
| [`bilibili.trends.list`](https://feedmcp.com/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili trending searches | $0.003 |
| [`bilibili.videos.comments.replies.list`](https://feedmcp.com/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili comment replies | $0.003 |
| [`bilibili.users.search`](https://feedmcp.com/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili account search | $0.003 |

## Steps

1. Identify what the user gave you. Videos take the BV ID; users take the UID after space.bilibili.com/
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-bilibili/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-bilibili/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Bilibili data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-bilibili/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-bilibili/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-bilibili/](https://feedmcp.com/skills/feedmcp-bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
