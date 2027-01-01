---
title: "How do I export TikTok Shop product listings and buyer reviews via API? | FeedMCP"
description: "FeedMCP includes 8 TikTok Shop endpoints. Four cost $0.006/call: tiktok.shop.products.search, tiktok.shop.products.get (with price and stock per variant),…"
canonical: "https://feedmcp.com/answers/export-tiktok-shop-products-and-reviews/"
---
[Answers](../answers.md)


# How do I export TikTok Shop product listings and buyer reviews via API?

FeedMCP includes 8 TikTok Shop endpoints. Four cost **$0.006/call**: `tiktok.shop.products.search`, `tiktok.shop.products.get` (with price and stock per variant), `tiktok.shop.products.reviews.list` (with star rating, variant, photos and verified purchase flag), and `tiktok.shop.sellers.products.list`. Four more cost **$0.003/call**: best sellers (`tiktok.shop.bestsellers.list`), the category list (`tiktok.shop.categories.list`), category products (`tiktok.shop.categories.products.list`) and creators (`tiktok.shop.creators.get`).

Pulling 100 buyer reviews to analyze sizing issues, defects and shipping complaints costs roughly $0.04, and pairs directly with TikTok video & creator endpoints under the same key.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [TikTok Shop product search](https://feedmcp.com/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.products.search` | $0.006 | Search TikTok Shop products by keyword: title, price, rating, review count, units sold, shop and image, by country, page by page |
| [TikTok Shop product](https://feedmcp.com/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.products.get` | $0.006 | One TikTok Shop product: title, description, images, price, list price, price and stock of each variant, units sold, rating, reviews, category, and the shop's rating, followers and total sales |
| [TikTok Shop product reviews](https://feedmcp.com/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.products.reviews.list` | $0.006 | A product's buyer reviews: text, stars, time, variant bought, images and verified purchase, about 10 a page, page by page |
| [TikTok Shop seller products](https://feedmcp.com/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.sellers.products.list` | $0.006 | A shop's products: title, price, rating, reviews, units sold and image, by best sellers or newest, 20 a page |
| [TikTok Shop best sellers](https://feedmcp.com/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.bestsellers.list` | $0.003 | Hot-selling products of one country store by total units sold, the whole list in one call (up to 50): rank, title, price, list price, units sold, rating, reviews, shop and image. Mexico, Japan and six Southeast Asian countries |
| [TikTok Shop categories](https://feedmcp.com/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.categories.list` | $0.003 | Every first- and second-level TikTok Shop category, about 240: ID, English name, parent, link and image; the ID goes straight into the category products endpoint and is the same in every country store |
| [TikTok Shop category products](https://feedmcp.com/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.categories.products.list` | $0.003 | Products in one TikTok Shop category: title, price, list price, units sold, rating, reviews, shop and image, by country store, 10–20 a page, page by page |
| [TikTok Shop creator](https://feedmcp.com/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.creators.get` | $0.003 | How a TikTok creator sells: followers, products in the showcase, total units sold, average views, the categories they sell in and bio |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Search TikTok Shop for "portable blender", inspect the top 3 products and summarize common complaints from buyer reviews

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/tiktok/shop/products/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.006"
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

### How do I export TikTok Shop product listings and buyer reviews via API?

FeedMCP includes 8 TikTok Shop endpoints. Four cost **$0.006/call**: `tiktok.shop.products.search`, `tiktok.shop.products.get` (with price and stock per variant), `tiktok.shop.products.reviews.list` (with star rating, variant, photos and verified purchase flag), and `tiktok.shop.sellers.products.list`. Four more cost **$0.003/call**: best sellers (`tiktok.shop.bestsellers.list`), the category list (`tiktok.shop.categories.list`), category products (`tiktok.shop.categories.products.list`) and creators (`tiktok.shop.creators.get`).

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.003 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export TikTok video comments to CSV for product research?](https://feedmcp.com/answers/export-tiktok-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API?](https://feedmcp.com/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/export-tiktok-shop-products-and-reviews/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
