---
title: "Weibo data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Weibo data Agent Skill: use it when the user needs public Weibo data. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-weibo/"
---
# Weibo data (Agent Skill)

FeedMCP's Weibo data Agent Skill: use it when the user needs public Weibo data. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free.

## Typical requests

- What is Weibo saying about this?
- What is trending on Weibo?
- This user's recent Weibo posts

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`weibo.trends.list`](https://feedmcp.com/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo trending searches | $0.003 |
| [`weibo.posts.get`](https://feedmcp.com/apis/weibo/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo post | $0.003 |
| [`weibo.posts.comments.list`](https://feedmcp.com/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo post comments | $0.003 |
| [`weibo.users.get`](https://feedmcp.com/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo user profile | $0.003 |
| [`weibo.users.posts.list`](https://feedmcp.com/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo user posts | $0.003 |
| [`weibo.posts.search`](https://feedmcp.com/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo realtime search | $0.003 |
| [`weibo.comments.replies.list`](https://feedmcp.com/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo comment replies | $0.003 |
| [`weibo.users.search`](https://feedmcp.com/apis/weibo/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo account search | $0.003 |

## Steps

1. Identify what the user gave you. A post ID is the number or code in a post link; a user ID is the number after /u/
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-weibo/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-weibo/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Weibo data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-weibo/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-weibo/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-weibo/](https://feedmcp.com/skills/feedmcp-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
