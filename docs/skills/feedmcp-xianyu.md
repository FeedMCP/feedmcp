---
title: "Xianyu (Goofish) data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Xianyu (Goofish) data Agent Skill: use it when the user needs public Xianyu (Goofish) data. Claude, Codex, Cursor and other agents call 4 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-xianyu/"
---
# Xianyu (Goofish) data (Agent Skill)

FeedMCP's Xianyu (Goofish) data Agent Skill: use it when the user needs public Xianyu (Goofish) data. Claude, Codex, Cursor and other agents call 4 endpoints step by step. Failed calls are free.

## Typical requests

- What do used iPhone 15 Pro phones cost on Xianyu now?
- Find used cameras on Xianyu for 500–3000 yuan, newest first
- Condition and interest for this Xianyu listing
- What else does this Xianyu seller have for sale?
- What is trending on Xianyu now?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`xianyu.products.search`](https://feedmcp.com/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xianyu listing search | $0.025 |
| [`xianyu.products.get`](https://feedmcp.com/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xianyu listing | $0.025 |
| [`xianyu.sellers.products.list`](https://feedmcp.com/apis/xianyu/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xianyu seller listings | $0.003 |
| [`xianyu.trends.list`](https://feedmcp.com/apis/xianyu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xianyu trending searches | $0.003 |

## Steps

1. Identify what the user gave you. A listing ID is the number after goofish.com/item?id= ; the link itself works too. A seller ID is shop.id in listing results
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-xianyu/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-xianyu/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Xianyu (Goofish) data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-xianyu/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-xianyu/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-xianyu/](https://feedmcp.com/skills/feedmcp-xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
