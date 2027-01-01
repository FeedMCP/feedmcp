---
title: "Etsy data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Etsy data Agent Skill: use it when the user needs public Etsy data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-etsy/"
---
# Etsy data (Agent Skill)

FeedMCP's Etsy data Agent Skill: use it when the user needs public Etsy data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free.

## Typical requests

- Search Etsy for ceramic mugs with prices and shop ratings
- Which tags does this Etsy listing use?
- What do similar Etsy listings cost?
- What has this Etsy shop listed recently?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`etsy.products.search`](https://feedmcp.com/apis/etsy/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Etsy search | $0.006 |
| [`etsy.products.get`](https://feedmcp.com/apis/etsy/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Etsy listing | $0.006 |
| [`etsy.shops.products.list`](https://feedmcp.com/apis/etsy/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Etsy shop listings | $0.003 |

## Steps

1. Identify what the user gave you. A listing ID is the number after /listing/ in a listing link; a shop takes its name, after /shop/ in the link; the links themselves work too
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-etsy/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-etsy/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Etsy data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-etsy/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-etsy/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-etsy/](https://feedmcp.com/skills/feedmcp-etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
