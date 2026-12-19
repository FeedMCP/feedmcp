---
title: "X (Twitter) data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's X (Twitter) data Agent Skill: use it when the user needs public X (Twitter) data. Claude, Codex, Cursor and other agents call 21 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-x/"
---
# X (Twitter) data (Agent Skill)

FeedMCP's X (Twitter) data Agent Skill: use it when the user needs public X (Twitter) data. Claude, Codex, Cursor and other agents call 21 endpoints step by step. Failed calls are free.

## Typical requests

- Search X posts on this topic
- This X account's followers and recent posts
- Replies and reposts of this post

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`x.posts.search`](https://feedmcp.com/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X post search | $0.01 |
| [`x.posts.get`](https://feedmcp.com/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X post | $0.003 |
| [`x.posts.replies.list`](https://feedmcp.com/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X post replies | $0.003 |
| [`x.users.get`](https://feedmcp.com/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X profile | $0.003 |
| [`x.users.posts.list`](https://feedmcp.com/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X account posts | $0.003 |
| [`x.trends.list`](https://feedmcp.com/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X trends | $0.01 |
| [`x.users.followers.list`](https://feedmcp.com/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X user followers | $0.003 |
| [`x.users.following.list`](https://feedmcp.com/apis/x/users/following/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X user following | $0.003 |
| [`x.posts.retweeters.list`](https://feedmcp.com/apis/x/posts/retweeters/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X post retweeters | $0.003 |
| [`x.communities.get`](https://feedmcp.com/apis/x/communities/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X community | $0.003 |
| [`x.communities.members.list`](https://feedmcp.com/apis/x/communities/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X community members | $0.003 |
| [`x.communities.posts.list`](https://feedmcp.com/apis/x/communities/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X community posts | $0.003 |
| [`x.lists.posts.list`](https://feedmcp.com/apis/x/lists/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X list posts | $0.003 |
| [`x.lists.members.list`](https://feedmcp.com/apis/x/lists/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X list members | $0.003 |
| [`x.lists.followers.list`](https://feedmcp.com/apis/x/lists/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X list followers | $0.003 |
| [`x.posts.quotes.list`](https://feedmcp.com/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X post quotes | $0.01 |
| [`x.users.mentions.list`](https://feedmcp.com/apis/x/users/mentions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X user mentions | $0.01 |
| [`x.posts.thread.list`](https://feedmcp.com/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X thread | $0.025 |
| [`x.posts.article.get`](https://feedmcp.com/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X article | $0.003 |
| [`x.users.search`](https://feedmcp.com/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X account search | $0.012 |
| [`x.posts.transcript.get`](https://feedmcp.com/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X video transcript | $0.006 |

## Steps

1. Identify what the user gave you. A post ID is the number after /status/ in a link; an account is the username after @ (without the @)
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-x/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-x/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the X (Twitter) data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-x/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-x/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-x/](https://feedmcp.com/skills/feedmcp-x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
