---
title: "LinkedIn data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's LinkedIn data Agent Skill: use it when the user needs public LinkedIn data. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-linkedin/"
---
# LinkedIn data (Agent Skill)

FeedMCP's LinkedIn data Agent Skill: use it when the user needs public LinkedIn data. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free.

## Typical requests

- Show this company's LinkedIn page and recent posts
- Search LinkedIn posts on this topic
- What ads is this company running on LinkedIn?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`linkedin.posts.search`](https://feedmcp.com/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | LinkedIn post search | $0.006 |
| [`linkedin.posts.get`](https://feedmcp.com/apis/linkedin/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | LinkedIn post | $0.006 |
| [`linkedin.users.get`](https://feedmcp.com/apis/linkedin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | LinkedIn profile | $0.006 |
| [`linkedin.companies.get`](https://feedmcp.com/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | LinkedIn company | $0.006 |
| [`linkedin.companies.posts.list`](https://feedmcp.com/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | LinkedIn company posts | $0.006 |
| [`linkedin.ads.search`](https://feedmcp.com/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | LinkedIn ad search | $0.006 |
| [`linkedin.ads.get`](https://feedmcp.com/apis/linkedin/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | LinkedIn ad | $0.006 |
| [`linkedin.posts.transcript.get`](https://feedmcp.com/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | LinkedIn video transcript | $0.006 |

## Steps

1. Identify what the user gave you. A person is the part after /in/, a company the part after /company/; a post is its link or its activity number
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-linkedin/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-linkedin/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the LinkedIn data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-linkedin/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-linkedin/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-linkedin/](https://feedmcp.com/skills/feedmcp-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
