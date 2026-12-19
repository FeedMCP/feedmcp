---
title: "Bilibili video search Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Bilibili video search Agent Skill: use it when the user wants Bilibili videos for a keyword or from an uploader. Claude, Codex, Cursor and other agents call 6 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/bilibili-video-search/"
---
# Bilibili video search (Agent Skill)

FeedMCP's Bilibili video search Agent Skill: use it when the user wants Bilibili videos for a keyword or from an uploader. Claude, Codex, Cursor and other agents call 6 endpoints step by step. Failed calls are free.

## Typical requests

- Search Bilibili for review videos of this product
- Most watched Bilibili videos on this topic
- What has this uploader posted recently?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`bilibili.videos.search`](https://feedmcp.com/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili video search | $0.003 |
| [`bilibili.videos.get`](https://feedmcp.com/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili video | $0.003 |
| [`bilibili.users.search`](https://feedmcp.com/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili account search | $0.003 |
| [`bilibili.users.get`](https://feedmcp.com/apis/bilibili/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili uploader profile | $0.003 |
| [`bilibili.users.videos.list`](https://feedmcp.com/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili uploader videos | $0.003 |
| [`bilibili.trends.list`](https://feedmcp.com/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili trending searches | $0.003 |

## Steps

1. Search videos by keyword, or start from an uploader's video list.
2. Open the top videos for plays, danmaku count, coins and favorites.
3. Summarize which angles and formats get the most plays.

## Install

- SKILL.md: [/.well-known/agent-skills/bilibili-video-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/bilibili-video-search/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Bilibili video search skill?

Save https://feedmcp.com/.well-known/agent-skills/bilibili-video-search/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/bilibili-video-search/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/bilibili-video-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/bilibili-video-search/](https://feedmcp.com/skills/bilibili-video-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
