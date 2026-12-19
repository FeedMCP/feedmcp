---
title: "Instagram Reels search Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Instagram Reels search Agent Skill: use it when the user wants Instagram Reels or posts for a keyword, hashtag or account. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/instagram-reels-search/"
---
# Instagram Reels search (Agent Skill)

FeedMCP's Instagram Reels search Agent Skill: use it when the user wants Instagram Reels or posts for a keyword, hashtag or account. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free.

## Typical requests

- Search Instagram Reels for this keyword
- What has this Instagram account posted recently?
- Top posts under this hashtag

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`instagram.reels.search`](https://feedmcp.com/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram reels search | $0.006 |
| [`instagram.hashtags.posts.list`](https://feedmcp.com/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram hashtag posts | $0.006 |
| [`instagram.posts.get`](https://feedmcp.com/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram post | $0.006 |
| [`instagram.posts.comments.list`](https://feedmcp.com/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram post comments | $0.006 |
| [`instagram.users.get`](https://feedmcp.com/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram profile | $0.003 |
| [`instagram.users.posts.list`](https://feedmcp.com/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram account posts | $0.006 |
| [`instagram.posts.transcript.get`](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram transcript | $0.006 |

## Steps

1. Search Reels by keyword, list a hashtag's posts, or start from an account.
2. Open the top posts for plays, likes and comments.
3. Transcribe Reels whose spoken content matters.

## Install

- SKILL.md: [/.well-known/agent-skills/instagram-reels-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/instagram-reels-search/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Instagram Reels search skill?

Save https://feedmcp.com/.well-known/agent-skills/instagram-reels-search/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/instagram-reels-search/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/instagram-reels-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/instagram-reels-search/](https://feedmcp.com/skills/instagram-reels-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
