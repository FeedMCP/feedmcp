---
title: "Amazon data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Amazon data Agent Skill: use it when the user needs public Amazon data. Claude, Codex, Cursor and other agents call 9 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-amazon/"
---
# Amazon data (Agent Skill)

FeedMCP's Amazon data Agent Skill: use it when the user needs public Amazon data. Claude, Codex, Cursor and other agents call 9 endpoints step by step. Failed calls are free.

## Typical requests

- Search Amazon for water bottles with prices and ratings
- Price and best seller rank of this Amazon product
- Is this Amazon product at its lowest price?
- Which sellers offer this Amazon product?
- Amazon best sellers in kitchen
- What do reviews of this ASIN complain about?
- How many units of this Amazon product are left?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`amazon.products.search`](https://feedmcp.com/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Amazon search | $0.01 |
| [`amazon.products.get`](https://feedmcp.com/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Amazon product | $0.006 |
| [`amazon.products.price_history.get`](https://feedmcp.com/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Amazon price history | $0.025 |
| [`amazon.products.offers.list`](https://feedmcp.com/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Amazon offers | $0.025 |
| [`amazon.products.stock.get`](https://feedmcp.com/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Amazon product stock | $0.0087 |
| [`amazon.sellers.products.list`](https://feedmcp.com/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Amazon seller products | $0.003 |
| [`amazon.products.reviews.list`](https://feedmcp.com/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Amazon product reviews | $0.006 |
| [`amazon.bestsellers.list`](https://feedmcp.com/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Amazon best sellers | $0.006 |
| [`amazon.categories.products.list`](https://feedmcp.com/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Amazon category products | $0.03 |

## Steps

1. Identify what the user gave you. A product ID is the ASIN: the 10 letters and digits after /dp/ in a product link; the link itself works too, and sets the country store. A seller ID starts with A and follows seller= or me= in a link
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-amazon/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-amazon/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Amazon data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-amazon/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-amazon/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-amazon/](https://feedmcp.com/skills/feedmcp-amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
