---
title: "Account audit Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Account audit Agent Skill: use it when the user gives one account and wants a health check of its audience, cadence and engagement. Claude, Codex, Cursor and other agents call 13 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/account-audit/"
---
# Account audit (Agent Skill)

FeedMCP's Account audit Agent Skill: use it when the user gives one account and wants a health check of its audience, cadence and engagement. Claude, Codex, Cursor and other agents call 13 endpoints step by step. Failed calls are free.

## Typical requests

- How is this creator doing: followers, posting frequency, engagement?
- Does this account look like it has fake engagement?
- Audit this account for me

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.users.get`](https://feedmcp.com/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account | $0.003 |
| [`douyin.users.videos.list`](https://feedmcp.com/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account videos | $0.003 |
| [`xiaohongshu.users.get`](https://feedmcp.com/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu creator profile | $0.03 |
| [`xiaohongshu.users.notes.list`](https://feedmcp.com/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu creator notes | $0.03 |
| [`wechat_mp.accounts.get`](https://feedmcp.com/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Official Account profile | $0.03 |
| [`wechat_mp.accounts.articles.list`](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Official Account articles | $0.03 |
| [`wechat_mp.articles.stats`](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat article reads and engagement | $0.03 |
| [`bilibili.users.get`](https://feedmcp.com/apis/bilibili/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili uploader profile | $0.003 |
| [`weibo.users.get`](https://feedmcp.com/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo user profile | $0.003 |
| [`tiktok.users.get`](https://feedmcp.com/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok profile | $0.003 |
| [`youtube.channels.get`](https://feedmcp.com/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube channel | $0.003 |
| [`instagram.users.get`](https://feedmcp.com/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram profile | $0.003 |
| [`x.users.get`](https://feedmcp.com/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X profile | $0.003 |

## Steps

1. Fetch the profile for follower count and bio, then one or two pages of recent posts.
2. Compute posting frequency, median and spread of likes, comments and shares, and engagement relative to followers.
3. Look for warning signs: likes far out of line with comments, sudden spikes, or very low comment quality.
4. Summarize strengths, weaknesses and two or three concrete suggestions.

## Install

- SKILL.md: [/.well-known/agent-skills/account-audit/SKILL.md](https://feedmcp.com/.well-known/agent-skills/account-audit/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Account audit skill?

Save https://feedmcp.com/.well-known/agent-skills/account-audit/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/account-audit/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/account-audit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/account-audit/](https://feedmcp.com/skills/account-audit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
