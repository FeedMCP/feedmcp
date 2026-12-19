---
title: "WeChat Official Accounts data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's WeChat Official Accounts data Agent Skill: use it when the user needs public WeChat Official Accounts data. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-wechat-mp/"
---
# WeChat Official Accounts data (Agent Skill)

FeedMCP's WeChat Official Accounts data Agent Skill: use it when the user needs public WeChat Official Accounts data. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free.

## Typical requests

- Convert this WeChat article to Markdown
- This Official Account's article history
- Search WeChat articles on this topic

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`wechat_mp.articles.get`](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat article full text | $0.03 |
| [`wechat_mp.articles.stats`](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat article reads and engagement | $0.03 |
| [`wechat_mp.articles.comments.list`](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat article comments | $0.03 |
| [`wechat_mp.accounts.get`](https://feedmcp.com/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Official Account profile | $0.03 |
| [`wechat_mp.accounts.articles.list`](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Official Account articles | $0.03 |
| [`wechat_mp.articles.comments.replies.list`](https://feedmcp.com/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat article comment replies | $0.03 |
| [`wechat_mp.articles.search`](https://feedmcp.com/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat article search | $0.03 |
| [`wechat_mp.accounts.owner.get`](https://feedmcp.com/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat account owner | $0.22 |

## Steps

1. Identify what the user gave you. Articles take an mp.weixin.qq.com link; accounts take the gh_… ID or the WeChat ID
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-wechat-mp/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-wechat-mp/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the WeChat Official Accounts data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-wechat-mp/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-wechat-mp/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-wechat-mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-wechat-mp/](https://feedmcp.com/skills/feedmcp-wechat-mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
