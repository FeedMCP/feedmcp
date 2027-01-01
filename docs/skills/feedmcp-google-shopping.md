---
title: "Google Shopping data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Google Shopping data Agent Skill: use it when the user needs public Google Shopping data. Claude, Codex, Cursor and other agents call 4 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-google-shopping/"
---
# Google Shopping data (Agent Skill)

FeedMCP's Google Shopping data Agent Skill: use it when the user needs public Google Shopping data. Claude, Codex, Cursor and other agents call 4 endpoints step by step. Failed calls are free.

## Typical requests

- Compare store prices for these earbuds on Google Shopping
- How much does this product cost in the US and in Germany?
- Find air fryers under $100 with store and rating
- What was the lowest price of this product in the past year?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`google_shopping.products.search`](https://feedmcp.com/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Google Shopping search | $0.003 |
| [`google_shopping.products.offers.list`](https://feedmcp.com/apis/google_shopping/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Google Shopping offers | $0.003 |
| [`google_shopping.products.reviews.list`](https://feedmcp.com/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Google Shopping product reviews | $0.003 |
| [`google_shopping.products.price_history.get`](https://feedmcp.com/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Google Shopping price history | $0.003 |

## Steps

1. Identify what the user gave you. Search takes a keyword, with country to pick the country; offers, reviews and price history take the id of a search result whose multi_store is true
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-google-shopping/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-google-shopping/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Google Shopping data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-google-shopping/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-google-shopping/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-google-shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-google-shopping/](https://feedmcp.com/skills/feedmcp-google-shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
