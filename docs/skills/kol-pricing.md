---
title: "Creator rates and reach Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Creator rates and reach Agent Skill: use it when the user is pricing a creator deal on Douyin or Xiaohongshu and wants rates, reach and audience data. Claude, Codex, Cursor and other agents call 10 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/kol-pricing/"
---
# Creator rates and reach (Agent Skill)

FeedMCP's Creator rates and reach Agent Skill: use it when the user is pricing a creator deal on Douyin or Xiaohongshu and wants rates, reach and audience data. Claude, Codex, Cursor and other agents call 10 endpoints step by step. Failed calls are free.

## Typical requests

- What does this Douyin creator charge on Xingtu?
- Show this Xiaohongshu creator's Pugongying rates and history
- Roughly how many views would a deal with this creator get?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.xingtu.creators.lookup`](https://feedmcp.com/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin account to Xingtu ID | $0.003 |
| [`douyin.xingtu.creators.get`](https://feedmcp.com/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator profile | $0.006 |
| [`douyin.xingtu.creators.rates.get`](https://feedmcp.com/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator rates | $0.06 |
| [`douyin.xingtu.creators.metrics`](https://feedmcp.com/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator performance | $0.006 |
| [`douyin.xingtu.creators.audience.get`](https://feedmcp.com/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator viewer profile | $0.006 |
| [`douyin.xingtu.creators.costs.get`](https://feedmcp.com/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xingtu creator cost estimate | $0.01 |
| [`xiaohongshu.pgy.creators.get`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY blogger profile | $0.06 |
| [`xiaohongshu.pgy.creators.metrics`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY blogger overview | $0.06 |
| [`xiaohongshu.pgy.creators.costs.history`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY blogger daily figures | $0.06 |
| [`xiaohongshu.pgy.creators.followers.get`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY blogger follower profile | $0.06 |

## Steps

1. Resolve the creator to their marketplace ID (Xingtu lookup accepts a Douyin profile link).
2. Fetch quoted rates, then spread metrics such as expected views and engagement.
3. Add audience profile (age, gender, region) to check fit with the brand.
4. Estimate cost per thousand views from the rate and expected views.

## Install

- SKILL.md: [/.well-known/agent-skills/kol-pricing/SKILL.md](https://feedmcp.com/.well-known/agent-skills/kol-pricing/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Creator rates and reach skill?

Save https://feedmcp.com/.well-known/agent-skills/kol-pricing/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/kol-pricing/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/kol-pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/kol-pricing/](https://feedmcp.com/skills/kol-pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
