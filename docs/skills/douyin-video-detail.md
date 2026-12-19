---
title: "Douyin video detail Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Douyin video detail Agent Skill: use it when the user gives a Douyin video link or share text and wants its data. Claude, Codex, Cursor and other agents call 1 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/douyin-video-detail/"
---
# Douyin video detail (Agent Skill)

FeedMCP's Douyin video detail Agent Skill: use it when the user gives a Douyin video link or share text and wants its data. Claude, Codex, Cursor and other agents call 1 endpoints step by step. Failed calls are free.

## Typical requests

- How many likes, comments and shares does this Douyin video have?
- Parse this Douyin share link
- When was this video posted and how long is it?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.videos.get`](https://feedmcp.com/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin video | $0.003 |

## Steps

1. Pass the link, short link or share text; the video ID is extracted for you.
2. Report caption, author, publish time, duration and metrics.

## Install

- SKILL.md: [/.well-known/agent-skills/douyin-video-detail/SKILL.md](https://feedmcp.com/.well-known/agent-skills/douyin-video-detail/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Douyin video detail skill?

Save https://feedmcp.com/.well-known/agent-skills/douyin-video-detail/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/douyin-video-detail/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/douyin-video-detail/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/douyin-video-detail/](https://feedmcp.com/skills/douyin-video-detail/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
