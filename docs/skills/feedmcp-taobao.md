---
title: "Taobao data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Taobao data Agent Skill: use it when the user needs public Taobao data. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-taobao/"
---
# Taobao data (Agent Skill)

FeedMCP's Taobao data Agent Skill: use it when the user needs public Taobao data. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free.

## Typical requests

- Search Taobao for wireless earbuds with prices after coupon and shops
- What does this Taobao product cost, and is it in stock?
- Price and stock of every variant of this Tmall product
- Compare this product on Taobao and JD.com

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`taobao.products.search`](https://feedmcp.com/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Taobao product search | $0.0209 |
| [`taobao.products.get`](https://feedmcp.com/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Taobao product | $0.007 |

## Steps

1. Identify what the user gave you. A product ID is the number after id= in a Taobao or Tmall product link; the link itself or an e.tb.cn share link works too
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-taobao/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-taobao/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Taobao data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-taobao/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-taobao/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-taobao/](https://feedmcp.com/skills/feedmcp-taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
