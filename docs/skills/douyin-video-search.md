---
title: "Douyin video search Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Douyin video search Agent Skill: use it when the user wants Douyin videos for a keyword. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/douyin-video-search/"
---
# Douyin video search (Agent Skill)

FeedMCP's Douyin video search Agent Skill: use it when the user wants Douyin videos for a keyword. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free.

## Typical requests

- Search Douyin for popular "air fryer" videos
- What Douyin videos exist on this topic?
- Find the most liked related videos from the past week

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.videos.search`](https://feedmcp.com/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin video search | $0.03 |
| [`douyin.index.videos.search`](https://feedmcp.com/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin high-index videos | $0.003 |
| [`douyin.videos.get`](https://feedmcp.com/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin video | $0.003 |

## Steps

1. Search with the keyword, using sort and time filters if the user gave them.
2. Open the top videos for full metrics if needed.
3. Summarize what the top videos have in common.

## Install

- SKILL.md: [/.well-known/agent-skills/douyin-video-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/douyin-video-search/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Douyin video search skill?

Save https://feedmcp.com/.well-known/agent-skills/douyin-video-search/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/douyin-video-search/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/douyin-video-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/douyin-video-search/](https://feedmcp.com/skills/douyin-video-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
