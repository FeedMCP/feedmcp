---
title: "Pinduoduo data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Pinduoduo data Agent Skill: use it when the user needs public Pinduoduo data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-pinduoduo/"
---
# Pinduoduo data (Agent Skill)

FeedMCP's Pinduoduo data Agent Skill: use it when the user needs public Pinduoduo data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free.

## Typical requests

- Search Pinduoduo for vacuum flasks by sales, with prices after coupons
- What does this Pinduoduo shop sell?
- Compare the Pinduoduo prices of these products
- Are these Pinduoduo products in the 10-billion subsidy programme?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`pinduoduo.products.search`](https://feedmcp.com/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Pinduoduo product search | $0.025 |
| [`pinduoduo.products.subsidy.list`](https://feedmcp.com/apis/pinduoduo/products/subsidy/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Pinduoduo subsidy check | $0.0093 |
| [`pinduoduo.shops.products.list`](https://feedmcp.com/apis/pinduoduo/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Pinduoduo shop products | $0.025 |

## Steps

1. Identify what the user gave you. A product ID is the number after goods_id= in a product link; a shop ID is shop.id in search results, or pass a shop link that contains mall_id=
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-pinduoduo/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-pinduoduo/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Pinduoduo data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-pinduoduo/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-pinduoduo/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-pinduoduo/](https://feedmcp.com/skills/feedmcp-pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
