---
title: "Xiaohongshu (RedNote) data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Xiaohongshu (RedNote) data Agent Skill: use it when the user needs public Xiaohongshu (RedNote) data. Claude, Codex, Cursor and other agents call 25 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-xiaohongshu/"
---
# Xiaohongshu (RedNote) data (Agent Skill)

FeedMCP's Xiaohongshu (RedNote) data Agent Skill: use it when the user needs public Xiaohongshu (RedNote) data. Claude, Codex, Cursor and other agents call 25 endpoints step by step. Failed calls are free.

## Typical requests

- Search Xiaohongshu for this keyword
- This Xiaohongshu creator's Pugongying rate
- What do the comments on this note say?
- What do buyers of this Xiaohongshu product say?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`xiaohongshu.notes.get`](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu note | $0.03 |
| [`xiaohongshu.notes.comments.list`](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu note comments | $0.03 |
| [`xiaohongshu.users.get`](https://feedmcp.com/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu creator profile | $0.03 |
| [`xiaohongshu.users.notes.list`](https://feedmcp.com/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu creator notes | $0.03 |
| [`xiaohongshu.notes.search`](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu note search | $0.04 |
| [`xiaohongshu.notes.comments.replies.list`](https://feedmcp.com/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu comment replies | $0.03 |
| [`xiaohongshu.users.search`](https://feedmcp.com/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu account search | $0.03 |
| [`xiaohongshu.pgy.creators.search`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY blogger search | $0.06 |
| [`xiaohongshu.pgy.creators.get`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY blogger profile | $0.06 |
| [`xiaohongshu.pgy.creators.metrics`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY blogger overview | $0.06 |
| [`xiaohongshu.pgy.creators.performance`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY blogger note performance | $0.06 |
| [`xiaohongshu.pgy.creators.costs.history`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY blogger daily figures | $0.06 |
| [`xiaohongshu.pgy.creators.followers.get`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY blogger follower profile | $0.06 |
| [`xiaohongshu.pgy.creators.followers.metrics`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY blogger follower quality | $0.06 |
| [`xiaohongshu.pgy.creators.followers.history`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY blogger follower history | $0.06 |
| [`xiaohongshu.pgy.creators.notes.list`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY blogger notes | $0.06 |
| [`xiaohongshu.pgy.creators.similar.list`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY similar bloggers | $0.06 |
| [`xiaohongshu.pgy.notes.get`](https://feedmcp.com/apis/xiaohongshu/pgy/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY note figures | $0.06 |
| [`xiaohongshu.pgy.notes.trending`](https://feedmcp.com/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY trending notes | $0.06 |
| [`xiaohongshu.pgy.keywords.metrics`](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY keyword overview | $0.06 |
| [`xiaohongshu.pgy.keywords.history`](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY keyword daily index | $0.06 |
| [`xiaohongshu.pgy.keywords.related`](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY related keywords | $0.06 |
| [`xiaohongshu.shop.products.search`](https://feedmcp.com/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu shop product search | $0.025 |
| [`xiaohongshu.shop.products.get`](https://feedmcp.com/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu shop product | $0.025 |
| [`xiaohongshu.shop.products.reviews.list`](https://feedmcp.com/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu product reviews | $0.0086 |

## Steps

1. Identify what the user gave you. A note ID is the part after /explore/ in a note link; a share link (xhslink.com) works too
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-xiaohongshu/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-xiaohongshu/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Xiaohongshu (RedNote) data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-xiaohongshu/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-xiaohongshu/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-xiaohongshu/](https://feedmcp.com/skills/feedmcp-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
