---
title: "Douyin data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Douyin data Agent Skill: use it when the user needs public Douyin data. Claude, Codex, Cursor and other agents call 31 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-douyin/"
---
# Douyin data (Agent Skill)

FeedMCP's Douyin data Agent Skill: use it when the user needs public Douyin data. Claude, Codex, Cursor and other agents call 31 endpoints step by step. Failed calls are free.

## Typical requests

- Export every video from this Douyin creator
- This creator's Xingtu rate
- Douyin index for this keyword
- Search the Douyin shop for vacuum flasks with prices

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.videos.get`](https://feedmcp.com/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin video | $0.003 |
| [`douyin.videos.comments.list`](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin video comments | $0.003 |
| [`douyin.users.get`](https://feedmcp.com/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account | $0.003 |
| [`douyin.users.videos.list`](https://feedmcp.com/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account videos | $0.003 |
| [`douyin.trends.list`](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin trending list | $0.003 |
| [`douyin.videos.search`](https://feedmcp.com/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin video search | $0.03 |
| [`douyin.videos.comments.replies.list`](https://feedmcp.com/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin comment replies | $0.003 |
| [`douyin.users.search`](https://feedmcp.com/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account search | $0.003 |
| [`douyin.xingtu.creators.lookup`](https://feedmcp.com/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account to Xingtu ID | $0.003 |
| [`douyin.xingtu.creators.search`](https://feedmcp.com/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator search | $0.006 |
| [`douyin.xingtu.creators.get`](https://feedmcp.com/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator profile | $0.006 |
| [`douyin.xingtu.creators.rates.get`](https://feedmcp.com/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator rates | $0.06 |
| [`douyin.xingtu.creators.followers.get`](https://feedmcp.com/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator follower profile | $0.006 |
| [`douyin.xingtu.creators.audience.get`](https://feedmcp.com/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator viewer profile | $0.006 |
| [`douyin.xingtu.creators.metrics`](https://feedmcp.com/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator performance | $0.006 |
| [`douyin.xingtu.creators.costs.get`](https://feedmcp.com/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator cost estimate | $0.01 |
| [`douyin.xingtu.creators.content_mix.get`](https://feedmcp.com/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator content mix | $0.006 |
| [`douyin.xingtu.creators.videos.list`](https://feedmcp.com/apis/douyin/xingtu/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator videos | $0.006 |
| [`douyin.xingtu.creators.similar.list`](https://feedmcp.com/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu similar creators | $0.003 |
| [`douyin.xingtu.videos.report.get`](https://feedmcp.com/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu video report | $0.006 |
| [`douyin.index.keywords.history`](https://feedmcp.com/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin keyword index | $0.01 |
| [`douyin.index.keywords.related`](https://feedmcp.com/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin related keywords | $0.003 |
| [`douyin.index.keywords.audience.get`](https://feedmcp.com/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin keyword audience | $0.003 |
| [`douyin.index.trends.list`](https://feedmcp.com/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin live topics | $0.003 |
| [`douyin.index.videos.search`](https://feedmcp.com/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin high-index videos | $0.003 |
| [`douyin.index.creators.metrics`](https://feedmcp.com/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin creator core figures | $0.003 |
| [`douyin.index.creators.audience.get`](https://feedmcp.com/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin creator audience (Ocean Engine) | $0.003 |
| [`douyin.index.creators.videos.list`](https://feedmcp.com/apis/douyin/index/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin creator top videos | $0.003 |
| [`douyin.users.history`](https://feedmcp.com/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account daily figures | $0.003 |
| [`douyin.shop.products.get`](https://feedmcp.com/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin shop product | $0.025 |
| [`douyin.shop.products.search`](https://feedmcp.com/apis/douyin/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin shop product search | $0.0124 |

## Steps

1. Identify what the user gave you. A video ID is the number after /video/; an account is the sec_user_id after /user/, not the Douyin handle
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-douyin/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-douyin/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Douyin data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-douyin/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-douyin/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-douyin/](https://feedmcp.com/skills/feedmcp-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
