---
title: "eBay data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's eBay data Agent Skill: use it when the user needs public eBay data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-ebay/"
---
# eBay data (Agent Skill)

FeedMCP's eBay data Agent Skill: use it when the user needs public eBay data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free.

## Typical requests

- What has this model sold for on eBay lately?
- Search eBay UK for refurbished iPhone 13
- Condition and seller rating of this eBay item

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`ebay.products.search`](https://feedmcp.com/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | eBay search | $0.006 |
| [`ebay.products.sold.search`](https://feedmcp.com/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | eBay sold listings | $0.006 |
| [`ebay.products.get`](https://feedmcp.com/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | eBay item | $0.003 |

## Steps

1. Identify what the user gave you. An item ID is the number after /itm/ in an item link; the link itself works too, and sets the country site
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-ebay/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-ebay/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the eBay data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-ebay/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-ebay/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-ebay/](https://feedmcp.com/skills/feedmcp-ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
