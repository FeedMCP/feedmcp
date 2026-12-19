---
title: "Meta Ad Library data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Meta Ad Library data Agent Skill: use it when the user needs public Meta Ad Library data. Claude, Codex, Cursor and other agents call 5 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-meta/"
---
# Meta Ad Library data (Agent Skill)

FeedMCP's Meta Ad Library data Agent Skill: use it when the user needs public Meta Ad Library data. Claude, Codex, Cursor and other agents call 5 endpoints step by step. Failed calls are free.

## Typical requests

- Which ads is this brand running on Facebook and Instagram?
- Search Meta ads in this category
- How long has this ad been running?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`meta.ads.search`](https://feedmcp.com/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Meta ad search | $0.006 |
| [`meta.advertisers.ads.list`](https://feedmcp.com/apis/meta/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Meta advertiser ads | $0.006 |
| [`meta.ads.get`](https://feedmcp.com/apis/meta/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Meta ad | $0.006 |
| [`meta.advertisers.search`](https://feedmcp.com/apis/meta/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Meta advertiser search | $0.006 |
| [`meta.ads.transcript.get`](https://feedmcp.com/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Meta ad transcript | $0.006 |

## Steps

1. Identify what the user gave you. An ad is the number after id= in a library link; an advertiser is its Facebook page ID (advertiser.id in an ad, or use the advertiser search)
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-meta/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-meta/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Meta Ad Library data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-meta/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-meta/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-meta/](https://feedmcp.com/skills/feedmcp-meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
