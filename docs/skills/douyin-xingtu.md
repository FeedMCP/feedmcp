---
title: "Douyin Xingtu creators Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Douyin Xingtu creators Agent Skill: use it when the user wants data from Douyin's official creator marketplace (Xingtu): rates, audience, reach. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/douyin-xingtu/"
---
# Douyin Xingtu creators (Agent Skill)

FeedMCP's Douyin Xingtu creators Agent Skill: use it when the user wants data from Douyin's official creator marketplace (Xingtu): rates, audience, reach. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free.

## Typical requests

- Show this creator's Xingtu rates and audience
- Search Xingtu for food creators
- Find Xingtu creators similar to this one

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.xingtu.creators.lookup`](https://feedmcp.com/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account to Xingtu ID | $0.003 |
| [`douyin.xingtu.creators.search`](https://feedmcp.com/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator search | $0.006 |
| [`douyin.xingtu.creators.get`](https://feedmcp.com/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator profile | $0.006 |
| [`douyin.xingtu.creators.rates.get`](https://feedmcp.com/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator rates | $0.06 |
| [`douyin.xingtu.creators.audience.get`](https://feedmcp.com/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator viewer profile | $0.006 |
| [`douyin.xingtu.creators.metrics`](https://feedmcp.com/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator performance | $0.006 |
| [`douyin.xingtu.creators.similar.list`](https://feedmcp.com/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu similar creators | $0.003 |
| [`douyin.xingtu.creators.videos.list`](https://feedmcp.com/apis/douyin/xingtu/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator videos | $0.006 |

## Steps

1. Look up by Douyin profile link, or search Xingtu by category.
2. Fetch profile, rates, metrics and audience.
3. Use similar creators to widen the shortlist.

## Install

- SKILL.md: [/.well-known/agent-skills/douyin-xingtu/SKILL.md](https://feedmcp.com/.well-known/agent-skills/douyin-xingtu/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Douyin Xingtu creators skill?

Save https://feedmcp.com/.well-known/agent-skills/douyin-xingtu/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/douyin-xingtu/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/douyin-xingtu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/douyin-xingtu/](https://feedmcp.com/skills/douyin-xingtu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
