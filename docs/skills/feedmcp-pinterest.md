---
title: "Pinterest data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Pinterest data Agent Skill: use it when the user needs public Pinterest data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-pinterest/"
---
# Pinterest data (Agent Skill)

FeedMCP's Pinterest data Agent Skill: use it when the user needs public Pinterest data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free.

## Typical requests

- Search Pinterest for this keyword
- Which pins are on this Pinterest board?
- Save count of this pin

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`pinterest.pins.search`](https://feedmcp.com/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Pinterest search | $0.006 |
| [`pinterest.pins.get`](https://feedmcp.com/apis/pinterest/pins/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Pinterest pin | $0.006 |
| [`pinterest.boards.pins.list`](https://feedmcp.com/apis/pinterest/boards/pins/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Pinterest board pins | $0.006 |

## Steps

1. Identify what the user gave you. A pin is the number after /pin/, or the link itself; a board takes its link (pinterest.com/user/board/)
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-pinterest/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-pinterest/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Pinterest data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-pinterest/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-pinterest/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-pinterest/](https://feedmcp.com/skills/feedmcp-pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
