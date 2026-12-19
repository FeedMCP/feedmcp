---
title: "Influencer search Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Influencer search Agent Skill: use it when the user wants a shortlist of creators for a category, budget or audience. Claude, Codex, Cursor and other agents call 10 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/influencer-search/"
---
# Influencer search (Agent Skill)

FeedMCP's Influencer search Agent Skill: use it when the user wants a shortlist of creators for a category, budget or audience. Claude, Codex, Cursor and other agents call 10 endpoints step by step. Failed calls are free.

## Typical requests

- Which creators should we work with for beauty on Douyin?
- Find 10 parenting creators on Xiaohongshu with 10k to 100k followers
- Find creators similar to this one

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.xingtu.creators.search`](https://feedmcp.com/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator search | $0.006 |
| [`douyin.xingtu.creators.similar.list`](https://feedmcp.com/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu similar creators | $0.003 |
| [`xiaohongshu.pgy.creators.search`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY blogger search | $0.06 |
| [`xiaohongshu.pgy.creators.similar.list`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY similar bloggers | $0.06 |
| [`douyin.users.search`](https://feedmcp.com/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account search | $0.003 |
| [`xiaohongshu.users.search`](https://feedmcp.com/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu account search | $0.03 |
| [`bilibili.users.search`](https://feedmcp.com/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili account search | $0.003 |
| [`tiktok.users.search`](https://feedmcp.com/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok account search | $0.003 |
| [`instagram.users.search`](https://feedmcp.com/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram account search | $0.006 |
| [`youtube.channels.search`](https://feedmcp.com/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube channel search | $0.003 |

## Steps

1. For Douyin and Xiaohongshu brand deals, search the official creator marketplaces (Xingtu and Pugongying) first: they include quotes and audience data.
2. For other platforms, use user search with category keywords, then fetch profiles.
3. Filter by follower range and recent engagement, and drop accounts that have not posted recently.
4. Return a shortlist with follower count, engagement, typical content and, where available, quoted price.

## Install

- SKILL.md: [/.well-known/agent-skills/influencer-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/influencer-search/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Influencer search skill?

Save https://feedmcp.com/.well-known/agent-skills/influencer-search/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/influencer-search/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/influencer-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/influencer-search/](https://feedmcp.com/skills/influencer-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
