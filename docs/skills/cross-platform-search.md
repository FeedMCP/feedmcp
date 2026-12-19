---
title: "Cross-platform search Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Cross-platform search Agent Skill: use it when the user wants one search across many platforms instead of searching each one. Claude, Codex, Cursor and other agents call 1 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/cross-platform-search/"
---
# Cross-platform search (Agent Skill)

FeedMCP's Cross-platform search Agent Skill: use it when the user wants one search across many platforms instead of searching each one. Claude, Codex, Cursor and other agents call 1 endpoints step by step. Failed calls are free.

## Typical requests

- Search this keyword on every platform at once
- What content exists about this topic across the web?
- Search Xiaohongshu, Douyin, Bilibili and Weibo together

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`search.posts`](https://feedmcp.com/social-listening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills#cross-platform-search) | One keyword searched on many platforms, merged into one list | sum of the platforms searched (up to 16); only successful platforms are charged |

## Steps

1. Call `search.posts` with the keyword; choose platforms if the user named some.
2. Read the per-platform results and note which platforms have the most relevant content.
3. If needed, go deeper with that platform's own search or comments endpoints.

## Install

- SKILL.md: [/.well-known/agent-skills/cross-platform-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/cross-platform-search/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Cross-platform search skill?

Save https://feedmcp.com/.well-known/agent-skills/cross-platform-search/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/cross-platform-search/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/cross-platform-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/cross-platform-search/](https://feedmcp.com/skills/cross-platform-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
