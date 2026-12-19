---
title: "WeChat search Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's WeChat search Agent Skill: use it when the user wants to search WeChat articles or Official Accounts by keyword. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/wechat-search/"
---
# WeChat search (Agent Skill)

FeedMCP's WeChat search Agent Skill: use it when the user wants to search WeChat articles or Official Accounts by keyword. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free.

## Typical requests

- Search WeChat for Official Account articles on this topic
- Find parenting Official Accounts
- Which WeChat articles mention our brand?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`wechat_mp.articles.search`](https://feedmcp.com/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat article search | $0.03 |
| [`wechat.accounts.search`](https://feedmcp.com/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat account search | $0.03 |
| [`wechat_mp.accounts.owner.get`](https://feedmcp.com/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat account owner | $0.22 |

## Steps

1. Search articles or accounts with the keyword.
2. Open the top results for content or account details.
3. Look up the registered owner of an account if the user needs it.

## Install

- SKILL.md: [/.well-known/agent-skills/wechat-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/wechat-search/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the WeChat search skill?

Save https://feedmcp.com/.well-known/agent-skills/wechat-search/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/wechat-search/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/wechat-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/wechat-search/](https://feedmcp.com/skills/wechat-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
