---
title: "Walmart data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Walmart data Agent Skill: use it when the user needs public Walmart data. Claude, Codex, Cursor and other agents call 4 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-walmart/"
---
# Walmart data (Agent Skill)

FeedMCP's Walmart data Agent Skill: use it when the user needs public Walmart data. Claude, Codex, Cursor and other agents call 4 endpoints step by step. Failed calls are free.

## Typical requests

- Search Walmart for air fryers with prices and ratings
- What do reviews of this Walmart product complain about?
- Compare Walmart and Amazon prices
- What sells best in this Walmart category?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`walmart.products.search`](https://feedmcp.com/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Walmart search | $0.006 |
| [`walmart.products.get`](https://feedmcp.com/apis/walmart/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Walmart product | $0.003 |
| [`walmart.categories.products.list`](https://feedmcp.com/apis/walmart/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Walmart category products | $0.003 |
| [`walmart.products.reviews.list`](https://feedmcp.com/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Walmart product reviews | $0.006 |

## Steps

1. Identify what the user gave you. A product ID is the number after /ip/ in a product link; a category is the number at the end of a browse link, such as 3944_1089430_37807; the links themselves work too
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-walmart/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-walmart/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Walmart data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-walmart/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-walmart/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-walmart/](https://feedmcp.com/skills/feedmcp-walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
