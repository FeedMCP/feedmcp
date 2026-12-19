---
title: "WeChat article export Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's WeChat article export Agent Skill: use it when the user gives a WeChat Official Account article link or account and wants the text, stats or history. Claude, Codex, Cursor and other agents call 5 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/wechat-article-export/"
---
# WeChat article export (Agent Skill)

FeedMCP's WeChat article export Agent Skill: use it when the user gives a WeChat Official Account article link or account and wants the text, stats or history. Claude, Codex, Cursor and other agents call 5 endpoints step by step. Failed calls are free.

## Typical requests

- Convert this WeChat article to Markdown
- How many reads and likes does this article have?
- Export this account's article history

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`wechat_mp.articles.get`](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat article full text | $0.03 |
| [`wechat_mp.articles.stats`](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat article reads and engagement | $0.03 |
| [`wechat_mp.articles.comments.list`](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat article comments | $0.03 |
| [`wechat_mp.accounts.get`](https://feedmcp.com/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Official Account profile | $0.03 |
| [`wechat_mp.accounts.articles.list`](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Official Account articles | $0.03 |

## Steps

1. For one article, fetch the content (as Markdown) and stats.
2. For an account, page through the article list, then fetch stats for the ones that matter.
3. Pull comments for articles where reader reaction matters.

## Try it without code

[Free online tool →](https://feedmcp.com/tools/wechat-article-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## Install

- SKILL.md: [/.well-known/agent-skills/wechat-article-export/SKILL.md](https://feedmcp.com/.well-known/agent-skills/wechat-article-export/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the WeChat article export skill?

Save https://feedmcp.com/.well-known/agent-skills/wechat-article-export/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/wechat-article-export/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/wechat-article-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/wechat-article-export/](https://feedmcp.com/skills/wechat-article-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
