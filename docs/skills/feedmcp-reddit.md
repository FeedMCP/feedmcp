---
title: "Reddit data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Reddit data Agent Skill: use it when the user needs public Reddit data. Claude, Codex, Cursor and other agents call 6 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-reddit/"
---
# Reddit data (Agent Skill)

FeedMCP's Reddit data Agent Skill: use it when the user needs public Reddit data. Claude, Codex, Cursor and other agents call 6 endpoints step by step. Failed calls are free.

## Typical requests

- What does Reddit think of this product?
- Top recent posts in this subreddit
- Summarize the comments on this Reddit thread

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`reddit.posts.search`](https://feedmcp.com/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Reddit post search | $0.006 |
| [`reddit.subreddits.posts.list`](https://feedmcp.com/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Subreddit posts | $0.006 |
| [`reddit.posts.get`](https://feedmcp.com/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Reddit post | $0.006 |
| [`reddit.posts.comments.list`](https://feedmcp.com/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Reddit post comments | $0.006 |
| [`reddit.subreddits.get`](https://feedmcp.com/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Subreddit | $0.006 |
| [`reddit.posts.transcript.get`](https://feedmcp.com/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Reddit video transcript | $0.006 |

## Steps

1. Identify what the user gave you. A subreddit is the name after r/ (without r/); a post is its link or the short ID after /comments/
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-reddit/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-reddit/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Reddit data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-reddit/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-reddit/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-reddit/](https://feedmcp.com/skills/feedmcp-reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
