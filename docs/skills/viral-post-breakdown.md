---
title: "Viral post breakdown Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Viral post breakdown Agent Skill: use it when the user shares one high-performing post and wants to understand why it worked. Claude, Codex, Cursor and other agents call 12 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/viral-post-breakdown/"
---
# Viral post breakdown (Agent Skill)

FeedMCP's Viral post breakdown Agent Skill: use it when the user shares one high-performing post and wants to understand why it worked. Claude, Codex, Cursor and other agents call 12 endpoints step by step. Failed calls are free.

## Typical requests

- Why did this video go viral?
- Break down the headline and structure of this hit article
- This post blew up: what can we borrow from it?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.videos.get`](https://feedmcp.com/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin video | $0.003 |
| [`xiaohongshu.notes.get`](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu note | $0.03 |
| [`wechat_mp.articles.get`](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat article full text | $0.03 |
| [`wechat_mp.articles.stats`](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat article reads and engagement | $0.03 |
| [`bilibili.videos.get`](https://feedmcp.com/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili video | $0.003 |
| [`tiktok.videos.get`](https://feedmcp.com/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok video | $0.003 |
| [`youtube.videos.get`](https://feedmcp.com/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube video | $0.003 |
| [`douyin.videos.comments.list`](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin video comments | $0.003 |
| [`xiaohongshu.notes.comments.list`](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu note comments | $0.03 |
| [`douyin.users.videos.list`](https://feedmcp.com/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account videos | $0.003 |
| [`youtube.videos.transcript.get`](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube transcript | $0.006 |
| [`tiktok.videos.transcript.get`](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok transcript | $0.006 |

## Steps

1. Fetch the post detail for its text, tags, duration and metrics. For videos, fetch the transcript where available.
2. Pull the author's recent posts to see how far above their normal this one is.
3. Read the top comments to learn what viewers reacted to.
4. Explain the hook, structure, topic and timing, and list what is reusable versus what was luck.

## Install

- SKILL.md: [/.well-known/agent-skills/viral-post-breakdown/SKILL.md](https://feedmcp.com/.well-known/agent-skills/viral-post-breakdown/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Viral post breakdown skill?

Save https://feedmcp.com/.well-known/agent-skills/viral-post-breakdown/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/viral-post-breakdown/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/viral-post-breakdown/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/viral-post-breakdown/](https://feedmcp.com/skills/viral-post-breakdown/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
