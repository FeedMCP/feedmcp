---
title: "Telegram data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Telegram data Agent Skill: use it when the user needs public Telegram data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-telegram/"
---
# Telegram data (Agent Skill)

FeedMCP's Telegram data Agent Skill: use it when the user needs public Telegram data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free.

## Typical requests

- What has this Telegram channel posted recently?
- How many subscribers does this channel have?
- Content and views of this Telegram message

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`telegram.channels.get`](https://feedmcp.com/apis/telegram/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Telegram channel | $0.003 |
| [`telegram.channels.posts.list`](https://feedmcp.com/apis/telegram/channels/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Telegram channel messages | $0.003 |
| [`telegram.posts.get`](https://feedmcp.com/apis/telegram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Telegram message | $0.003 |

## Steps

1. Identify what the user gave you. Public channels only: a channel is the name after t.me/, a message is the number after t.me/channel/
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-telegram/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-telegram/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Telegram data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-telegram/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-telegram/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-telegram/](https://feedmcp.com/skills/feedmcp-telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
