---
title: "How do I export TikTok Shop product listings and buyer reviews via API? | FeedMCP"
description: "FeedMCP includes 4 TikTok Shop endpoints at $0.004/call each: tiktok.shop.products.search, tiktok.shop.products.get, tiktok.shop.products.reviews.list (wit"
canonical: "https://feedmcp.com/answers/export-tiktok-shop-products-and-reviews/"
---
[Answers](../answers.md)


# How do I export TikTok Shop product listings and buyer reviews via API?

FeedMCP includes 4 TikTok Shop endpoints at **$0.004/call** each: `tiktok.shop.products.search`, `tiktok.shop.products.get`, `tiktok.shop.products.reviews.list` (with star rating, variant, photos and verified purchase flag), and `tiktok.shop.sellers.products.list`.

Pulling 100 buyer reviews to analyze sizing issues, defects and shipping complaints costs roughly $0.04, and pairs directly with TikTok video & creator endpoints under the same key.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [TikTok Shop product search](https://feedmcp.com/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.products.search` | $0.004 | Search TikTok Shop products by keyword: title, price, rating, review count, units sold, shop and image, by country, page by page |
| [TikTok Shop product](https://feedmcp.com/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.products.get` | $0.004 | One TikTok Shop product: title, images, price, list price, units sold, rating, reviews, category, and the shop's rating, followers and total sales |
| [TikTok Shop product reviews](https://feedmcp.com/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.products.reviews.list` | $0.004 | A product's buyer reviews: text, stars, time, variant bought, images and verified purchase, about 10 a page, page by page |
| [TikTok Shop seller products](https://feedmcp.com/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.sellers.products.list` | $0.004 | A shop's products: title, price, rating, reviews, units sold and image, by best sellers or newest, 20 a page |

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
  -H "X-Max-Price: 0.004"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.004 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### How do I export TikTok Shop product listings and buyer reviews via API?

FeedMCP includes 4 TikTok Shop endpoints at **$0.004/call** each: `tiktok.shop.products.search`, `tiktok.shop.products.get`, `tiktok.shop.products.reviews.list` (with star rating, variant, photos and verified purchase flag), and `tiktok.shop.sellers.products.list`.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.004 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to use TikHub-style Douyin, Xiaohongshu and TikTok endpoints in Claude or Cursor via a hosted MCP server?](https://feedmcp.com/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can Claude or Cursor read TikTok videos, transcripts, comments, ads and TikTok Shop?](https://feedmcp.com/answers/can-claude-read-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I batch export Xiaohongshu comments and replies to CSV or Excel?](https://feedmcp.com/answers/export-xiaohongshu-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/export-tiktok-shop-products-and-reviews/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
