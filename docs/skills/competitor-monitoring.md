---
title: "Competitor content monitoring Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Competitor content monitoring Agent Skill: use it when the user names competitor accounts or brands and wants their recent posts, posting cadence or best-performing content. Claude, Codex, Cursor and other agents call 13 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/competitor-monitoring/"
---
# Competitor content monitoring (Agent Skill)

FeedMCP's Competitor content monitoring Agent Skill: use it when the user names competitor accounts or brands and wants their recent posts, posting cadence or best-performing content. Claude, Codex, Cursor and other agents call 13 endpoints step by step. Failed calls are free.

## Typical requests

- What did our competitors post this week, and which post took off?
- Track recent posts from these accounts
- Compare engagement between our account and competitors over the last 30 days

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.users.videos.list`](https://feedmcp.com/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account videos | $0.003 |
| [`xiaohongshu.users.notes.list`](https://feedmcp.com/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu creator notes | $0.03 |
| [`wechat_mp.accounts.articles.list`](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Official Account articles | $0.03 |
| [`wechat_channels.users.videos.list`](https://feedmcp.com/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Channels account videos | $0.03 |
| [`weibo.users.posts.list`](https://feedmcp.com/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo user posts | $0.003 |
| [`bilibili.users.videos.list`](https://feedmcp.com/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili uploader videos | $0.003 |
| [`kuaishou.users.videos.list`](https://feedmcp.com/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou account videos | $0.03 |
| [`tiktok.users.videos.list`](https://feedmcp.com/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok account videos | $0.003 |
| [`youtube.channels.videos.list`](https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube channel videos | $0.003 |
| [`instagram.users.posts.list`](https://feedmcp.com/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram account posts | $0.006 |
| [`x.users.posts.list`](https://feedmcp.com/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X account posts | $0.003 |
| [`linkedin.companies.posts.list`](https://feedmcp.com/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | LinkedIn company posts | $0.006 |
| [`facebook.pages.posts.list`](https://feedmcp.com/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Facebook page posts | $0.006 |

## Steps

1. Resolve each account to its platform ID. If you only have a name, use the platform's user search endpoint first.
2. Pull each account's recent posts with the matching posts/videos list endpoint, one page per account to start.
3. Keep posts inside the requested time window and compute posting frequency and median engagement per account.
4. Flag posts far above the account's own median as hits, and summarize topics, formats and timing that worked.

## Try it without code

[Free online tool →](https://feedmcp.com/tools/douyin-creator-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## Install

- SKILL.md: [/.well-known/agent-skills/competitor-monitoring/SKILL.md](https://feedmcp.com/.well-known/agent-skills/competitor-monitoring/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Competitor content monitoring skill?

Save https://feedmcp.com/.well-known/agent-skills/competitor-monitoring/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/competitor-monitoring/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/competitor-monitoring/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/competitor-monitoring/](https://feedmcp.com/skills/competitor-monitoring/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
