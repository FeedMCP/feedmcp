---
title: "Dewu (POIZON) data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Dewu (POIZON) data Agent Skill: use it when the user needs public Dewu (POIZON) data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-dewu/"
---
# Dewu (POIZON) data (Agent Skill)

FeedMCP's Dewu (POIZON) data Agent Skill: use it when the user needs public Dewu (POIZON) data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free.

## Typical requests

- What does this pair cost on Dewu now?
- Retail price and style code of this Dewu product
- Compare the price of this pair on Dewu and Xianyu
- Search Dewu for this style code
- Price of every size of this pair

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`dewu.products.search`](https://feedmcp.com/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Dewu (POIZON) search | $0.0159 |
| [`dewu.products.sizes.get`](https://feedmcp.com/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Dewu (POIZON) price by size | $0.003 |
| [`dewu.products.get`](https://feedmcp.com/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Dewu (POIZON) product price | $0.025 |

## Steps

1. Identify what the user gave you. A Dewu product ID (SPU) is the number after spuId= in a product link; the product link or a share link works too. Product search returns international-store IDs: use those with the price-by-size endpoint, which also gives the matching SPU
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-dewu/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-dewu/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Dewu (POIZON) data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-dewu/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-dewu/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-dewu/](https://feedmcp.com/skills/feedmcp-dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
