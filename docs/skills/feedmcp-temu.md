---
title: "Temu data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Temu data Agent Skill: use it when the user needs public Temu data. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-temu/"
---
# Temu data (Agent Skill)

FeedMCP's Temu data Agent Skill: use it when the user needs public Temu data. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free.

## Typical requests

- Search Temu for water bottles by sales
- Price and stock of each variant of this Temu product
- How well does this Temu shop sell?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`temu.products.search`](https://feedmcp.com/apis/temu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Temu search | $0.006 |
| [`temu.products.get`](https://feedmcp.com/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Temu product | $0.01 |

## Steps

1. Identify what the user gave you. A product ID is the number after goods_id= or -g- in a product link; the link itself works too
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-temu/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-temu/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Temu data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-temu/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-temu/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-temu/](https://feedmcp.com/skills/feedmcp-temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
