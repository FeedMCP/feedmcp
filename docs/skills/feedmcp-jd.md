---
title: "JD.com data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's JD.com data Agent Skill: use it when the user needs public JD.com data. Claude, Codex, Cursor and other agents call 6 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-jd/"
---
# JD.com data (Agent Skill)

FeedMCP's JD.com data Agent Skill: use it when the user needs public JD.com data. Claude, Codex, Cursor and other agents call 6 endpoints step by step. Failed calls are free.

## Typical requests

- Search JD.com for vacuum flasks with prices and positive-review rates
- What does this JD.com product cost, and is it in stock?
- What do the negative reviews of this JD.com product say?
- Which of these JD.com products is reviewed better?
- Price and availability of every variant of this JD.com product
- What does this JD.com shop sell?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`jd.products.search`](https://feedmcp.com/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | JD.com product search | $0.03 |
| [`jd.products.get`](https://feedmcp.com/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | JD.com product | $0.01 |
| [`jd.products.skus.list`](https://feedmcp.com/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | JD.com product variants | $0.076 |
| [`jd.products.reviews.list`](https://feedmcp.com/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | JD.com product reviews | $0.025 |
| [`jd.shops.products.list`](https://feedmcp.com/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | JD.com shop products | $0.0079 |
| [`jd.products.images.get`](https://feedmcp.com/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | JD.com product description images | $0.025 |

## Steps

1. Identify what the user gave you. A product ID is the number after item.jd.com/ in a product link; the link itself works too
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-jd/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-jd/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the JD.com data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-jd/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-jd/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-jd/](https://feedmcp.com/skills/feedmcp-jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
