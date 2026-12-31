---
title: "Facebook data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Facebook data Agent Skill: use it when the user needs public Facebook data. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-facebook/"
---
# Facebook data (Agent Skill)

FeedMCP's Facebook data Agent Skill: use it when the user needs public Facebook data. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free.

## Typical requests

- What has this Facebook page posted recently?
- Comments on this Facebook post
- Transcribe this Facebook video

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`facebook.pages.get`](https://feedmcp.com/apis/facebook/pages/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Facebook page | $0.006 |
| [`facebook.pages.posts.list`](https://feedmcp.com/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Facebook page posts | $0.006 |
| [`facebook.posts.get`](https://feedmcp.com/apis/facebook/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Facebook post | $0.006 |
| [`facebook.posts.comments.list`](https://feedmcp.com/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Facebook post comments | $0.006 |
| [`facebook.posts.transcript.get`](https://feedmcp.com/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Facebook video transcript | $0.006 |
| [`facebook.marketplace.products.search`](https://feedmcp.com/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Facebook Marketplace search | $0.006 |
| [`facebook.marketplace.products.get`](https://feedmcp.com/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Facebook Marketplace listing | $0.003 |

## Steps

1. Identify what the user gave you. A public page is the name or number after facebook.com/, or the page link; a post takes its link
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-facebook/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-facebook/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Facebook data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-facebook/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-facebook/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-facebook/](https://feedmcp.com/skills/feedmcp-facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
