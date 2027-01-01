---
title: "Shopee data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Shopee data Agent Skill: use it when the user needs public Shopee data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-shopee/"
---
# Shopee data (Agent Skill)

FeedMCP's Shopee data Agent Skill: use it when the user needs public Shopee data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free.

## Typical requests

- Search Shopee Singapore for water bottles by price
- Which variants of this Shopee product are in stock?
- What do the bad reviews of this Shopee product say?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`shopee.products.search`](https://feedmcp.com/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Shopee search | $0.0099 |
| [`shopee.products.get`](https://feedmcp.com/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Shopee product content | $0.003 |
| [`shopee.products.reviews.list`](https://feedmcp.com/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Shopee product reviews | $0.0203 |

## Steps

1. Identify what the user gave you. A product ID is written as shop ID.item ID, such as 365724912.9329460325: it is the id in search results, and goes together with country; a product link is simpler and sets the country store
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-shopee/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-shopee/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Shopee data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-shopee/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-shopee/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-shopee/](https://feedmcp.com/skills/feedmcp-shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
