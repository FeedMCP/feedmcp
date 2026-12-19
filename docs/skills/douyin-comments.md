---
title: "Douyin comments Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Douyin comments Agent Skill: use it when the user gives a Douyin video link and wants its comments. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/douyin-comments/"
---
# Douyin comments (Agent Skill)

FeedMCP's Douyin comments Agent Skill: use it when the user gives a Douyin video link and wants its comments. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free.

## Typical requests

- Export the comments on this Douyin video to a spreadsheet
- What do the comments on this video say?
- Is anyone asking about price in the comments?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.videos.comments.list`](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin video comments | $0.003 |
| [`douyin.videos.comments.replies.list`](https://feedmcp.com/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin comment replies | $0.003 |

## Steps

1. Pass the video link to the comments endpoint and page with the cursor.
2. Fetch replies for comments with many replies.
3. Export as a table or summarize themes, weighted by likes.

## Try it without code

[Free online tool →](https://feedmcp.com/tools/douyin-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## Install

- SKILL.md: [/.well-known/agent-skills/douyin-comments/SKILL.md](https://feedmcp.com/.well-known/agent-skills/douyin-comments/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Douyin comments skill?

Save https://feedmcp.com/.well-known/agent-skills/douyin-comments/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/douyin-comments/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/douyin-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/douyin-comments/](https://feedmcp.com/skills/douyin-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
