---
title: "WeChat Index Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's WeChat Index Agent Skill: use it when the user wants WeChat Index (search heat on WeChat) for a keyword. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/wechat-index/"
---
# WeChat Index (Agent Skill)

FeedMCP's WeChat Index Agent Skill: use it when the user wants WeChat Index (search heat on WeChat) for a keyword. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free.

## Typical requests

- Look up the WeChat Index for this keyword
- Which of these two terms has a higher WeChat Index?
- Related hot terms on WeChat

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`wechat.index.history`](https://feedmcp.com/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Index | $0.22 |
| [`wechat.keywords.related`](https://feedmcp.com/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Search suggestions | $0.22 |

## Steps

1. Fetch the index history for each keyword.
2. Compare trends and peaks; add related terms.

## Try it without code

[Free online tool →](https://feedmcp.com/tools/wechat-index/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## Install

- SKILL.md: [/.well-known/agent-skills/wechat-index/SKILL.md](https://feedmcp.com/.well-known/agent-skills/wechat-index/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the WeChat Index skill?

Save https://feedmcp.com/.well-known/agent-skills/wechat-index/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/wechat-index/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/wechat-index/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/wechat-index/](https://feedmcp.com/skills/wechat-index/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
