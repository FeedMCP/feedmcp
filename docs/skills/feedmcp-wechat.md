---
title: "WeChat Search data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's WeChat Search data Agent Skill: use it when the user needs public WeChat Search data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-wechat/"
---
# WeChat Search data (Agent Skill)

FeedMCP's WeChat Search data Agent Skill: use it when the user needs public WeChat Search data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free.

## Typical requests

- Find this brand's Official Account in WeChat Search
- Look up the WeChat Index for this keyword
- Related WeChat hot terms

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`wechat.accounts.search`](https://feedmcp.com/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat account search | $0.03 |
| [`wechat.index.history`](https://feedmcp.com/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Index | $0.22 |
| [`wechat.keywords.related`](https://feedmcp.com/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Search suggestions | $0.22 |

## Steps

1. Identify what the user gave you. Just pass a keyword. Official accounts come back with their gh_… ID, Channels accounts with v2_…@finder, mini programs with their gh_… ID
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-wechat/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-wechat/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the WeChat Search data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-wechat/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-wechat/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-wechat/](https://feedmcp.com/skills/feedmcp-wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
