---
title: "Threads data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Threads data Agent Skill: use it when the user needs public Threads data. Claude, Codex, Cursor and other agents call 5 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-threads/"
---
# Threads data (Agent Skill)

FeedMCP's Threads data Agent Skill: use it when the user needs public Threads data. Claude, Codex, Cursor and other agents call 5 endpoints step by step. Failed calls are free.

## Typical requests

- Search Threads for this keyword
- What has this Threads account posted?
- Replies to this Threads post

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`threads.posts.search`](https://feedmcp.com/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Threads post search | $0.006 |
| [`threads.posts.get`](https://feedmcp.com/apis/threads/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Threads post | $0.006 |
| [`threads.posts.replies.list`](https://feedmcp.com/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Threads post replies | $0.006 |
| [`threads.users.get`](https://feedmcp.com/apis/threads/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Threads profile | $0.006 |
| [`threads.users.posts.list`](https://feedmcp.com/apis/threads/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Threads user posts | $0.006 |

## Steps

1. Identify what the user gave you. A post is its link (threads.com/@user/post/code) or just the code; an account is the username (without the @)
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-threads/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-threads/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Threads data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-threads/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-threads/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-threads/](https://feedmcp.com/skills/feedmcp-threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
