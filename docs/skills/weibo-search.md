---
title: "Weibo search and trending Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Weibo search and trending Agent Skill: use it when the user wants Weibo posts for a keyword, Weibo trending topics, or a Weibo user's posts. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/weibo-search/"
---
# Weibo search and trending (Agent Skill)

FeedMCP's Weibo search and trending Agent Skill: use it when the user wants Weibo posts for a keyword, Weibo trending topics, or a Weibo user's posts. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free.

## Typical requests

- What are people saying about this on Weibo?
- What is in Weibo's top 10 trending right now?
- What has this Weibo user posted lately?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`weibo.posts.search`](https://feedmcp.com/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo realtime search | $0.003 |
| [`weibo.trends.list`](https://feedmcp.com/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo trending searches | $0.003 |
| [`weibo.posts.get`](https://feedmcp.com/apis/weibo/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo post | $0.003 |
| [`weibo.posts.comments.list`](https://feedmcp.com/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo post comments | $0.003 |
| [`weibo.users.search`](https://feedmcp.com/apis/weibo/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo account search | $0.003 |
| [`weibo.users.get`](https://feedmcp.com/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo user profile | $0.003 |
| [`weibo.users.posts.list`](https://feedmcp.com/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo user posts | $0.003 |

## Steps

1. Search posts by keyword, or fetch the trending list.
2. Open the most reposted posts and pull their comments to read the reaction.
3. Summarize the main opinions and who is driving the discussion.

## Try it without code

[Free online tool →](https://feedmcp.com/tools/hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## Install

- SKILL.md: [/.well-known/agent-skills/weibo-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/weibo-search/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Weibo search and trending skill?

Save https://feedmcp.com/.well-known/agent-skills/weibo-search/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/weibo-search/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/weibo-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/weibo-search/](https://feedmcp.com/skills/weibo-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
