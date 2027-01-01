---
title: "TikTok data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's TikTok data Agent Skill: use it when the user needs public TikTok data. Claude, Codex, Cursor and other agents call 19 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-tiktok/"
---
# TikTok data (Agent Skill)

FeedMCP's TikTok data Agent Skill: use it when the user needs public TikTok data. Claude, Codex, Cursor and other agents call 19 endpoints step by step. Failed calls are free.

## Typical requests

- Look up this TikTok creator
- How is this product selling on TikTok Shop?
- What sells best on TikTok Shop Malaysia right now?
- Search the TikTok ad library for this brand

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`tiktok.videos.search`](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok video search | $0.003 |
| [`tiktok.videos.get`](https://feedmcp.com/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok video | $0.003 |
| [`tiktok.videos.comments.list`](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok video comments | $0.003 |
| [`tiktok.users.get`](https://feedmcp.com/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok profile | $0.003 |
| [`tiktok.users.videos.list`](https://feedmcp.com/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok account videos | $0.003 |
| [`tiktok.trends.list`](https://feedmcp.com/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok trending searches | $0.003 |
| [`tiktok.ads.search`](https://feedmcp.com/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok ad search | $0.006 |
| [`tiktok.ads.get`](https://feedmcp.com/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok ad | $0.006 |
| [`tiktok.shop.products.search`](https://feedmcp.com/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok Shop product search | $0.006 |
| [`tiktok.shop.products.get`](https://feedmcp.com/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok Shop product | $0.006 |
| [`tiktok.shop.products.reviews.list`](https://feedmcp.com/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok Shop product reviews | $0.006 |
| [`tiktok.shop.sellers.products.list`](https://feedmcp.com/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok Shop seller products | $0.006 |
| [`tiktok.shop.bestsellers.list`](https://feedmcp.com/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok Shop best sellers | $0.003 |
| [`tiktok.shop.categories.products.list`](https://feedmcp.com/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok Shop category products | $0.003 |
| [`tiktok.shop.categories.list`](https://feedmcp.com/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok Shop categories | $0.003 |
| [`tiktok.shop.creators.get`](https://feedmcp.com/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok Shop creator | $0.003 |
| [`tiktok.videos.comments.replies.list`](https://feedmcp.com/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok comment replies | $0.003 |
| [`tiktok.users.search`](https://feedmcp.com/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok account search | $0.003 |
| [`tiktok.videos.transcript.get`](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok transcript | $0.006 |

## Steps

1. Identify what the user gave you. A video ID is the number after /video/ in a video link; an account is the username after @ (without the @); a TikTok Shop product is the number after /pdp/, a shop is shop.id in a product
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-tiktok/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-tiktok/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the TikTok data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-tiktok/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-tiktok/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-tiktok/](https://feedmcp.com/skills/feedmcp-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
