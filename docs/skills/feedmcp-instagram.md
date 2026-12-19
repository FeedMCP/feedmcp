---
title: "Instagram data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Instagram data Agent Skill: use it when the user needs public Instagram data. Claude, Codex, Cursor and other agents call 9 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-instagram/"
---
# Instagram data (Agent Skill)

FeedMCP's Instagram data Agent Skill: use it when the user needs public Instagram data. Claude, Codex, Cursor and other agents call 9 endpoints step by step. Failed calls are free.

## Typical requests

- Look up this Instagram account
- Comments on this Instagram post
- Search Reels on this topic

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`instagram.users.get`](https://feedmcp.com/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram profile | $0.003 |
| [`instagram.users.posts.list`](https://feedmcp.com/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram account posts | $0.006 |
| [`instagram.posts.get`](https://feedmcp.com/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram post | $0.006 |
| [`instagram.posts.comments.list`](https://feedmcp.com/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram post comments | $0.006 |
| [`instagram.hashtags.posts.list`](https://feedmcp.com/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram hashtag posts | $0.006 |
| [`instagram.reels.search`](https://feedmcp.com/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram reels search | $0.006 |
| [`instagram.posts.comments.replies.list`](https://feedmcp.com/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram comment replies | $0.006 |
| [`instagram.users.search`](https://feedmcp.com/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram account search | $0.006 |
| [`instagram.posts.transcript.get`](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram transcript | $0.006 |

## Steps

1. Identify what the user gave you. A post is the shortcode after /p/ or /reel/, or the link itself; accounts take the username (without the @)
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-instagram/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-instagram/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Instagram data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-instagram/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-instagram/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-instagram/](https://feedmcp.com/skills/feedmcp-instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
