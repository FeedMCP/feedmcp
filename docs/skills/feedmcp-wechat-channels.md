---
title: "WeChat Channels data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's WeChat Channels data Agent Skill: use it when the user needs public WeChat Channels data. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-wechat-channels/"
---
# WeChat Channels data (Agent Skill)

FeedMCP's WeChat Channels data Agent Skill: use it when the user needs public WeChat Channels data. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free.

## Typical requests

- Search WeChat Channels for this keyword
- What has this Channels creator posted?
- Comments on this Channels video

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`wechat_channels.users.get`](https://feedmcp.com/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Channels profile | $0.03 |
| [`wechat_channels.users.videos.list`](https://feedmcp.com/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Channels account videos | $0.03 |
| [`wechat_channels.videos.get`](https://feedmcp.com/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Channels video | $0.03 |
| [`wechat_channels.videos.comments.list`](https://feedmcp.com/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Channels video comments | $0.03 |
| [`wechat_channels.videos.search`](https://feedmcp.com/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Channels video search | $0.03 |
| [`wechat_channels.videos.comments.replies.list`](https://feedmcp.com/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Channels comment replies | $0.025 |
| [`wechat_channels.users.live_replays.list`](https://feedmcp.com/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Channels live replays | $0.09 |

## Steps

1. Identify what the user gave you. An account is the v2_…@finder ID; a video is the numeric object ID (id in an account's video list) or the id in video search results (export/…)
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-wechat-channels/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-wechat-channels/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the WeChat Channels data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-wechat-channels/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-wechat-channels/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-wechat-channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-wechat-channels/](https://feedmcp.com/skills/feedmcp-wechat-channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
