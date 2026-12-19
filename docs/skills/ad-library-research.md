---
title: "Ad library research Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Ad library research Agent Skill: use it when the user wants to see competitors' paid ads, creatives or messaging. Claude, Codex, Cursor and other agents call 12 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/ad-library-research/"
---
# Ad library research (Agent Skill)

FeedMCP's Ad library research Agent Skill: use it when the user wants to see competitors' paid ads, creatives or messaging. Claude, Codex, Cursor and other agents call 12 endpoints step by step. Failed calls are free.

## Typical requests

- What ads are competitors running on Facebook and Google?
- Search TikTok ads in this category
- What selling points do this brand's ads push?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`meta.advertisers.search`](https://feedmcp.com/apis/meta/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Meta advertiser search | $0.006 |
| [`meta.ads.search`](https://feedmcp.com/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Meta ad search | $0.006 |
| [`meta.advertisers.ads.list`](https://feedmcp.com/apis/meta/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Meta advertiser ads | $0.006 |
| [`meta.ads.get`](https://feedmcp.com/apis/meta/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Meta ad | $0.006 |
| [`meta.ads.transcript.get`](https://feedmcp.com/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Meta ad transcript | $0.006 |
| [`google.advertisers.search`](https://feedmcp.com/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Google advertiser search | $0.006 |
| [`google.advertisers.ads.list`](https://feedmcp.com/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Google advertiser ads | $0.006 |
| [`google.ads.get`](https://feedmcp.com/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Google ad | $0.006 |
| [`linkedin.ads.search`](https://feedmcp.com/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | LinkedIn ad search | $0.006 |
| [`linkedin.ads.get`](https://feedmcp.com/apis/linkedin/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | LinkedIn ad | $0.006 |
| [`tiktok.ads.search`](https://feedmcp.com/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok ad search | $0.006 |
| [`tiktok.ads.get`](https://feedmcp.com/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok ad | $0.006 |

## Steps

1. Find the advertiser on each library by name, then list its ads; or search ads by keyword for a whole category.
2. Open the most relevant ads for full creative text, media and run dates. Transcribe video ads where possible.
3. Group ads by message and offer, and note how long each has been running (long-running ads usually perform).

## Install

- SKILL.md: [/.well-known/agent-skills/ad-library-research/SKILL.md](https://feedmcp.com/.well-known/agent-skills/ad-library-research/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Ad library research skill?

Save https://feedmcp.com/.well-known/agent-skills/ad-library-research/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/ad-library-research/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/ad-library-research/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/ad-library-research/](https://feedmcp.com/skills/ad-library-research/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
