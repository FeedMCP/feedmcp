---
title: "X (Twitter) post search Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's X (Twitter) post search Agent Skill: use it when the user wants X (Twitter) posts for a keyword, an account's posts, or replies to a post. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/x-search/"
---
# X (Twitter) post search (Agent Skill)

FeedMCP's X (Twitter) post search Agent Skill: use it when the user wants X (Twitter) posts for a keyword, an account's posts, or replies to a post. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free.

## Typical requests

- Search X for what people say about this product
- What has this X account posted lately?
- What do the replies to this post say?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`x.posts.search`](https://feedmcp.com/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X post search | $0.01 |
| [`x.posts.get`](https://feedmcp.com/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X post | $0.003 |
| [`x.posts.replies.list`](https://feedmcp.com/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X post replies | $0.003 |
| [`x.posts.quotes.list`](https://feedmcp.com/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X post quotes | $0.01 |
| [`x.users.get`](https://feedmcp.com/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X profile | $0.003 |
| [`x.users.posts.list`](https://feedmcp.com/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X account posts | $0.003 |
| [`x.trends.list`](https://feedmcp.com/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X trends | $0.01 |

## Steps

1. Search posts with the keyword (X search operators work), or start from an account.
2. Open the most engaged posts and pull replies and quotes.
3. Summarize opinions and the accounts driving them.

## Install

- SKILL.md: [/.well-known/agent-skills/x-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/x-search/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the X (Twitter) post search skill?

Save https://feedmcp.com/.well-known/agent-skills/x-search/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/x-search/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/x-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/x-search/](https://feedmcp.com/skills/x-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
