---
title: "Xiaohongshu comments Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Xiaohongshu comments Agent Skill: use it when the user gives a Xiaohongshu note link and wants its comments. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/xiaohongshu-comments/"
---
# Xiaohongshu comments (Agent Skill)

FeedMCP's Xiaohongshu comments Agent Skill: use it when the user gives a Xiaohongshu note link and wants its comments. Claude, Codex, Cursor and other agents call 2 endpoints step by step. Failed calls are free.

## Typical requests

- Export the comments on this Xiaohongshu note
- What are people asking under this note?
- Are there complaints in the comments?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`xiaohongshu.notes.comments.list`](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu note comments | $0.03 |
| [`xiaohongshu.notes.comments.replies.list`](https://feedmcp.com/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu comment replies | $0.03 |

## Steps

1. Pass the note link (share links work) to the comments endpoint and page with the cursor.
2. Fetch replies for comments with many replies.
3. Group questions, praise and complaints.

## Try it without code

[Free online tool →](https://feedmcp.com/tools/xiaohongshu-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## Install

- SKILL.md: [/.well-known/agent-skills/xiaohongshu-comments/SKILL.md](https://feedmcp.com/.well-known/agent-skills/xiaohongshu-comments/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Xiaohongshu comments skill?

Save https://feedmcp.com/.well-known/agent-skills/xiaohongshu-comments/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/xiaohongshu-comments/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/xiaohongshu-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/xiaohongshu-comments/](https://feedmcp.com/skills/xiaohongshu-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
