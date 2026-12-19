---
title: "TikTok video search Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's TikTok video search Agent Skill: use it when the user wants TikTok videos for a keyword or from a creator. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/tiktok-video-search/"
---
# TikTok video search (Agent Skill)

FeedMCP's TikTok video search Agent Skill: use it when the user wants TikTok videos for a keyword or from a creator. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free.

## Typical requests

- Search TikTok for popular videos on this keyword
- Which TikTok videos feature this product?
- Show recent video stats for this TikTok creator

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`tiktok.videos.search`](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok video search | $0.003 |
| [`tiktok.videos.get`](https://feedmcp.com/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok video | $0.003 |
| [`tiktok.videos.comments.list`](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok video comments | $0.003 |
| [`tiktok.users.search`](https://feedmcp.com/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok account search | $0.003 |
| [`tiktok.users.get`](https://feedmcp.com/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok profile | $0.003 |
| [`tiktok.users.videos.list`](https://feedmcp.com/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok account videos | $0.003 |
| [`tiktok.trends.list`](https://feedmcp.com/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok trending searches | $0.003 |

## Steps

1. Search videos by keyword, or start from a creator's username.
2. Open the top videos for plays, likes, shares and saves.
3. Pull comments or transcripts for the videos worth studying.

## Install

- SKILL.md: [/.well-known/agent-skills/tiktok-video-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/tiktok-video-search/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the TikTok video search skill?

Save https://feedmcp.com/.well-known/agent-skills/tiktok-video-search/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/tiktok-video-search/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/tiktok-video-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/tiktok-video-search/](https://feedmcp.com/skills/tiktok-video-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
