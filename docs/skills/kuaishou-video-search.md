---
title: "Kuaishou video search Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Kuaishou video search Agent Skill: use it when the user wants Kuaishou videos for a keyword or from a creator. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/kuaishou-video-search/"
---
# Kuaishou video search (Agent Skill)

FeedMCP's Kuaishou video search Agent Skill: use it when the user wants Kuaishou videos for a keyword or from a creator. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free.

## Typical requests

- Search Kuaishou for popular videos on this keyword
- Kuaishou selling videos in this category
- What has this Kuaishou creator posted recently?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`kuaishou.videos.search`](https://feedmcp.com/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou video search | $0.03 |
| [`kuaishou.videos.get`](https://feedmcp.com/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou video | $0.003 |
| [`kuaishou.videos.comments.list`](https://feedmcp.com/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou video comments | $0.003 |
| [`kuaishou.users.search`](https://feedmcp.com/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou account search | $0.03 |
| [`kuaishou.users.get`](https://feedmcp.com/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou profile | $0.03 |
| [`kuaishou.users.videos.list`](https://feedmcp.com/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou account videos | $0.03 |
| [`kuaishou.trends.list`](https://feedmcp.com/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou trending | $0.003 |

## Steps

1. Search videos by keyword, or start from a creator.
2. Open the top videos for metrics and pull comments where useful.
3. Summarize what the best-performing videos have in common.

## Install

- SKILL.md: [/.well-known/agent-skills/kuaishou-video-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/kuaishou-video-search/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Kuaishou video search skill?

Save https://feedmcp.com/.well-known/agent-skills/kuaishou-video-search/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/kuaishou-video-search/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/kuaishou-video-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/kuaishou-video-search/](https://feedmcp.com/skills/kuaishou-video-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
