---
title: "Alibaba.com data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Alibaba.com data Agent Skill: use it when the user needs public Alibaba.com data. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-alibaba/"
---
# Alibaba.com data (Agent Skill)

FeedMCP's Alibaba.com data Agent Skill: use it when the user needs public Alibaba.com data. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free.

## Typical requests

- Find yoga mat suppliers on Alibaba.com with price tiers and minimum order
- Which certificates does this Alibaba.com product have?
- Find LED strip suppliers in Vietnam

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`alibaba.products.search`](https://feedmcp.com/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Alibaba.com search | $0.006 |
| [`alibaba.products.get`](https://feedmcp.com/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Alibaba.com product | $0.003 |

## Steps

1. Identify what the user gave you. A product ID is the number before .html at the end of a product link; the link itself works too
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-alibaba/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-alibaba/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Alibaba.com data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-alibaba/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-alibaba/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-alibaba/](https://feedmcp.com/skills/feedmcp-alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
