---
title: "Douyin creator and videos Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Douyin creator and videos Agent Skill: use it when the user wants a Douyin creator's profile or video list, or to find creators by keyword. Claude, Codex, Cursor and other agents call 4 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/douyin-creator/"
---
# Douyin creator and videos (Agent Skill)

FeedMCP's Douyin creator and videos Agent Skill: use it when the user wants a Douyin creator's profile or video list, or to find creators by keyword. Claude, Codex, Cursor and other agents call 4 endpoints step by step. Failed calls are free.

## Typical requests

- Export every video from this Douyin creator
- How many followers does this creator have and what did they post recently?
- Find home-decor creators on Douyin

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.users.search`](https://feedmcp.com/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account search | $0.003 |
| [`douyin.users.get`](https://feedmcp.com/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account | $0.003 |
| [`douyin.users.videos.list`](https://feedmcp.com/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account videos | $0.003 |
| [`douyin.users.history`](https://feedmcp.com/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account daily figures | $0.003 |

## Steps

1. Resolve the creator: a profile link or sec_uid works directly; otherwise search by name.
2. Fetch the profile, then page through the video list.
3. Sort videos by likes or shares to find hits; use history for follower growth.

## Try it without code

[Free online tool →](https://feedmcp.com/tools/douyin-creator-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## Install

- SKILL.md: [/.well-known/agent-skills/douyin-creator/SKILL.md](https://feedmcp.com/.well-known/agent-skills/douyin-creator/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Douyin creator and videos skill?

Save https://feedmcp.com/.well-known/agent-skills/douyin-creator/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/douyin-creator/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/douyin-creator/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/douyin-creator/](https://feedmcp.com/skills/douyin-creator/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
