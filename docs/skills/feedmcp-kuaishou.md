---
title: "Kuaishou data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Kuaishou data Agent Skill: use it when the user needs public Kuaishou data. Claude, Codex, Cursor and other agents call 9 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-kuaishou/"
---
# Kuaishou data (Agent Skill)

FeedMCP's Kuaishou data Agent Skill: use it when the user needs public Kuaishou data. Claude, Codex, Cursor and other agents call 9 endpoints step by step. Failed calls are free.

## Typical requests

- Search Kuaishou for this keyword
- This Kuaishou creator's recent videos
- What is on Kuaishou's trending list?
- Which products sell best on Kuaishou right now?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`kuaishou.videos.search`](https://feedmcp.com/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou video search | $0.03 |
| [`kuaishou.videos.get`](https://feedmcp.com/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou video | $0.003 |
| [`kuaishou.videos.comments.list`](https://feedmcp.com/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou video comments | $0.003 |
| [`kuaishou.users.get`](https://feedmcp.com/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou profile | $0.03 |
| [`kuaishou.users.videos.list`](https://feedmcp.com/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou account videos | $0.03 |
| [`kuaishou.trends.list`](https://feedmcp.com/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou trending | $0.003 |
| [`kuaishou.shop.bestsellers.list`](https://feedmcp.com/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou Shop best sellers | $0.003 |
| [`kuaishou.videos.comments.replies.list`](https://feedmcp.com/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou comment replies | $0.003 |
| [`kuaishou.users.search`](https://feedmcp.com/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou account search | $0.03 |

## Steps

1. Identify what the user gave you. A video ID is the 3x… code after photoId= in a share link; an account is the numeric user ID (author.id in a video)
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-kuaishou/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-kuaishou/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Kuaishou data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-kuaishou/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-kuaishou/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-kuaishou/](https://feedmcp.com/skills/feedmcp-kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
