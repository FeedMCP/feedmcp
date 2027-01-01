---
title: "1688 data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's 1688 data Agent Skill: use it when the user needs public 1688 data. Claude, Codex, Cursor and other agents call 9 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-alibaba1688/"
---
# 1688 data (Agent Skill)

FeedMCP's 1688 data Agent Skill: use it when the user needs public 1688 data. Claude, Codex, Cursor and other agents call 9 endpoints step by step. Failed calls are free.

## Typical requests

- Find suppliers for this product on 1688
- Find the same product on 1688 from this picture
- Wholesale price and minimum order of this 1688 product
- What do buyers of this 1688 product say?
- Find factories on 1688 that make this product
- What does this 1688 factory sell, and at what price tiers?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`alibaba1688.products.search`](https://feedmcp.com/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | 1688 product search | $0.01 |
| [`alibaba1688.products.get`](https://feedmcp.com/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | 1688 product | $0.01 |
| [`alibaba1688.products.reviews.list`](https://feedmcp.com/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | 1688 product reviews | $0.025 |
| [`alibaba1688.products.image.search`](https://feedmcp.com/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | 1688 image search | $0.025 |
| [`alibaba1688.shops.get`](https://feedmcp.com/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | 1688 shop | $0.006 |
| [`alibaba1688.shops.products.list`](https://feedmcp.com/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | 1688 shop products | $0.025 |
| [`alibaba1688.factories.search`](https://feedmcp.com/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | 1688 factory search | $0.025 |
| [`alibaba1688.factories.products.list`](https://feedmcp.com/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | 1688 factory products | $0.0079 |
| [`alibaba1688.factories.get`](https://feedmcp.com/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | 1688 factory profile | $0.006 |

## Steps

1. Identify what the user gave you. A product ID is the number after /offer/ in a product link; the link itself works too
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-alibaba1688/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-alibaba1688/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the 1688 data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-alibaba1688/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-alibaba1688/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-alibaba1688/](https://feedmcp.com/skills/feedmcp-alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
