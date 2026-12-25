---
title: "WeChat Channels videos Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's WeChat Channels videos Agent Skill: use it when the user wants WeChat Channels videos, creators or comments. Claude, Codex, Cursor and other agents call 6 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/wechat-channels-videos/"
---
# WeChat Channels videos (Agent Skill)

FeedMCP's WeChat Channels videos Agent Skill: use it when the user wants WeChat Channels videos, creators or comments. Claude, Codex, Cursor and other agents call 6 endpoints step by step. Failed calls are free.

## Typical requests

- Search WeChat Channels for this keyword
- What has this Channels creator posted recently?
- Show comments on this Channels video

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`wechat_channels.videos.search`](https://feedmcp.com/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Channels video search | $0.03 |
| [`wechat_channels.videos.get`](https://feedmcp.com/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Channels video | $0.03 |
| [`wechat_channels.users.get`](https://feedmcp.com/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Channels profile | $0.03 |
| [`wechat_channels.users.videos.list`](https://feedmcp.com/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Channels account videos | $0.03 |
| [`wechat_channels.videos.comments.list`](https://feedmcp.com/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Channels video comments | $0.03 |
| [`wechat_channels.users.live_replays.list`](https://feedmcp.com/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Channels live replays | $0.09 |

## Steps

1. Search videos by keyword, or start from a creator.
2. Fetch video detail and the creator's recent videos.
3. Pull comments where audience reaction matters.

## Try it without code

[Free online tool →](https://feedmcp.com/tools/wechat-channels-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## Install

- SKILL.md: [/.well-known/agent-skills/wechat-channels-videos/SKILL.md](https://feedmcp.com/.well-known/agent-skills/wechat-channels-videos/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the WeChat Channels videos skill?

Save https://feedmcp.com/.well-known/agent-skills/wechat-channels-videos/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/wechat-channels-videos/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/wechat-channels-videos/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/wechat-channels-videos/](https://feedmcp.com/skills/wechat-channels-videos/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
