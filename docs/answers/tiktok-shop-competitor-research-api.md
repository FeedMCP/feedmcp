---
title: "How can I use an API for TikTok Shop product research, store tracking and review mining? | FeedMCP"
description: "Start with FeedMCP's best-seller list (tiktok.shop.bestsellers.list) and category products (tiktok.shop.categories.products.list) at $0.003/call. Then, at…"
canonical: "https://feedmcp.com/answers/tiktok-shop-competitor-research-api/"
---
[Answers](../answers.md)


# How can I use an API for TikTok Shop product research, store tracking and review mining?

Start with FeedMCP's best-seller list (`tiktok.shop.bestsellers.list`) and category products (`tiktok.shop.categories.products.list`) at **$0.003/call**. Then, at **$0.006/call**, search products (`tiktok.shop.products.search`), track competitor store catalogs (`tiktok.shop.sellers.products.list`), read product details (`tiktok.shop.products.get`) and mine verified buyer reviews with star ratings and variants (`tiktok.shop.products.reviews.list`).

Pair with `tiktok.videos.search` and `tiktok.ads.search` to connect best-selling SKUs, winning video creatives, active ads and buyer review gaps.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [TikTok Shop best sellers](https://feedmcp.com/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.bestsellers.list` | $0.003 | Hot-selling products of one country store by total units sold, the whole list in one call (up to 50): rank, title, price, list price, units sold, rating, reviews, shop and image. Mexico, Japan and six Southeast Asian countries |
| [TikTok Shop category products](https://feedmcp.com/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.categories.products.list` | $0.003 | Products in one TikTok Shop category: title, price, list price, units sold, rating, reviews, shop and image, by country store, 10–20 a page, page by page |
| [TikTok Shop product search](https://feedmcp.com/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.products.search` | $0.006 | Search TikTok Shop products by keyword: title, price, rating, review count, units sold, shop and image, by country, page by page |
| [TikTok Shop seller products](https://feedmcp.com/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.sellers.products.list` | $0.006 | A shop's products: title, price, rating, reviews, units sold and image, by best sellers or newest, 20 a page |
| [TikTok Shop product](https://feedmcp.com/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.products.get` | $0.006 | One TikTok Shop product: title, description, images, price, list price, price and stock of each variant, units sold, rating, reviews, category, and the shop's rating, followers and total sales |
| [TikTok Shop product reviews](https://feedmcp.com/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.products.reviews.list` | $0.006 | A product's buyer reviews: text, stars, time, variant bought, images and verified purchase, about 10 a page, page by page |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> List all products in this TikTok Shop store and analyze pros and cons from the top-reviewed SKU

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/tiktok/shop/bestsellers/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.003"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.003 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### How can I use an API for TikTok Shop product research, store tracking and review mining?

Start with FeedMCP's best-seller list (`tiktok.shop.bestsellers.list`) and category products (`tiktok.shop.categories.products.list`) at **$0.003/call**. Then, at **$0.006/call**, search products (`tiktok.shop.products.search`), track competitor store catalogs (`tiktok.shop.sellers.products.list`), read product details (`tiktok.shop.products.get`) and mine verified buyer reviews with star ratings and variants (`tiktok.shop.products.reviews.list`).

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.003 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How do I track competitor ads across Meta, Google, TikTok and LinkedIn with one API?](https://feedmcp.com/answers/track-competitor-ads-meta-google-tiktok-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/tiktok-shop-competitor-research-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
