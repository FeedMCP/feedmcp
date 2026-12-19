---
title: "Product research Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Product research Agent Skill: use it when the user is choosing products to sell or wants real buyer feedback on a product. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/product-research/"
---
# Product research (Agent Skill)

FeedMCP's Product research Agent Skill: use it when the user is choosing products to sell or wants real buyer feedback on a product. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free.

## Typical requests

- What sells well in this category on TikTok Shop?
- What do buyers say in this product's reviews?
- How do Xiaohongshu users rate this product?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`tiktok.shop.products.search`](https://feedmcp.com/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok Shop product search | $0.006 |
| [`tiktok.shop.products.get`](https://feedmcp.com/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok Shop product | $0.006 |
| [`tiktok.shop.products.reviews.list`](https://feedmcp.com/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok Shop product reviews | $0.006 |
| [`tiktok.shop.sellers.products.list`](https://feedmcp.com/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok Shop seller products | $0.006 |
| [`xiaohongshu.notes.search`](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu note search | $0.04 |
| [`xiaohongshu.notes.comments.list`](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu note comments | $0.03 |
| [`douyin.videos.search`](https://feedmcp.com/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin video search | $0.03 |

## Steps

1. Search products by keyword and compare price, sales and rating.
2. For shortlisted products, pull reviews and group complaints and praise.
3. Cross-check with Xiaohongshu and Douyin posts to see how the product is talked about outside the store.

## Install

- SKILL.md: [/.well-known/agent-skills/product-research/SKILL.md](https://feedmcp.com/.well-known/agent-skills/product-research/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Product research skill?

Save https://feedmcp.com/.well-known/agent-skills/product-research/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/product-research/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/product-research/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/product-research/](https://feedmcp.com/skills/product-research/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
