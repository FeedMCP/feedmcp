---
title: "Google Ads Transparency data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Google Ads Transparency data Agent Skill: use it when the user needs public Google Ads Transparency data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-google/"
---
# Google Ads Transparency data (Agent Skill)

FeedMCP's Google Ads Transparency data Agent Skill: use it when the user needs public Google Ads Transparency data. Claude, Codex, Cursor and other agents call 3 endpoints step by step. Failed calls are free.

## Typical requests

- Which Google ads is this company running?
- Search Google Ads Transparency for this advertiser
- Creative and regions of this Google ad

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`google.advertisers.ads.list`](https://feedmcp.com/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Google advertiser ads | $0.006 |
| [`google.ads.get`](https://feedmcp.com/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Google ad | $0.006 |
| [`google.advertisers.search`](https://feedmcp.com/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Google advertiser search | $0.006 |

## Steps

1. Identify what the user gave you. An advertiser is the AR… ID (find it with the advertiser search) or its domain; an ad is its link or "AR…/CR…"
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-google/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-google/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Google Ads Transparency data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-google/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-google/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-google/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-google/](https://feedmcp.com/skills/feedmcp-google/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
