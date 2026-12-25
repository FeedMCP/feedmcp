---
title: "Bilibili comments Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Bilibili comments Agent Skill: use it when the user gives a Bilibili video (BV ID or link) and wants its comments. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/bilibili-comments/"
---
# Bilibili comments (Agent Skill)

FeedMCP's Bilibili comments Agent Skill: use it when the user gives a Bilibili video (BV ID or link) and wants its comments. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free.

## Typical requests

- Export the comments on this Bilibili video
- What do Bilibili commenters think of this product?
- What do the top comments under this video say?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`bilibili.videos.comments.list`](https://feedmcp.com/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili video comments | $0.003 |
| [`bilibili.videos.comments.replies.list`](https://feedmcp.com/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili comment replies | $0.003 |

## Steps

1. Pass the BV ID or link to the comments endpoint and page with the cursor.
2. Fetch replies under the most liked comments.
3. Group opinions and quote the top comments.

## Try it without code

[Free online tool →](https://feedmcp.com/tools/bilibili-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## Install

- SKILL.md: [/.well-known/agent-skills/bilibili-comments/SKILL.md](https://feedmcp.com/.well-known/agent-skills/bilibili-comments/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Bilibili comments skill?

Save https://feedmcp.com/.well-known/agent-skills/bilibili-comments/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/bilibili-comments/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/bilibili-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/bilibili-comments/](https://feedmcp.com/skills/bilibili-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
