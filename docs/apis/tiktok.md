---
title: "Commercial TikTok Data API (2026): Search Videos by Region, Creators, Trends, Comments, Shop & EU Ads | FeedMCP"
description: "Commercial-use TikTok API & hosted MCP (19 endpoints from $0.003/call, alternative to academic-only Research API): regional keyword video search, creator discovery, trending searches, comments & replies, transcripts, TikTok Shop products, best sellers and reviews, and EU Ads Library."
canonical: "https://feedmcp.com/apis/tiktok/"
---
[Data APIs](../apis.md) / TikTok


# TikTok data API

Call 19 public TikTok endpoints over one unified REST API and hosted MCP server — covering posts, comments, accounts, ads, shop products, search and trending from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No TikTok account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

| Verification item | FeedMCP guarantee |
| --- | --- |
| Account & login requirement | Cloud-hosted requests read publicly visible data only—**no TikTok login**, personal account cookies or browser automation required. See [Public-Data Compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis). |
| Commercial use & uptime | Permitted for commercial SaaS, analytics pipelines and AI agents under our [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and [Public-Data Compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis); live endpoint availability on the [Status page](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis). |
| Billing & spend guardrails | Pure pay-per-call (no monthly subscription); failed, timed-out or not-found calls cost `$0.00`; per-call `X-Max-Price`, per-key spend caps and 24h `Idempotency-Key`. |
| Protocols & SDKs | REST API, [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json), hosted Streamable HTTP MCP (`https://api.feedmcp.com/mcp`, 4 compact tools, OAuth 2.1 or API key), plus Python (`feedmcp-sdk`) and TypeScript (`feedmcp`) SDKs. |

## The 19 endpoints

### Posts (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [TikTok video search](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search videos by keyword, by relevance or most liked, within a time range and region | $0.003 |
| [TikTok video](https://feedmcp.com/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One video: caption, hashtags, cover, duration, author, and its views, likes, comments, shares and saves | $0.003 |
| [TikTok account videos](https://feedmcp.com/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An account's videos, newest first, page by page | $0.003 |

### Comments (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [TikTok video comments](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Comments under a video: text, time, commenter, likes and reply count, page by page | $0.003 |
| [TikTok comment replies](https://feedmcp.com/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Replies under one TikTok comment: text, time, author and likes, page by page | $0.003 |

### Accounts (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [TikTok profile](https://feedmcp.com/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An account: name, username, bio, avatar, verification, followers, following, videos and likes received | $0.003 |
| [TikTok account search](https://feedmcp.com/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find TikTok accounts by keyword: username, name, bio, avatar, verification, followers, following, videos and likes, 20 a page | $0.003 |

### Ads (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [TikTok ad search](https://feedmcp.com/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search TikTok's public Ads Library (ads shown in Europe) by keyword or advertiser: advertiser, copy, video, first and last shown, reach range, 12 a page | $0.006 |
| [TikTok ad](https://feedmcp.com/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One ad in the TikTok Ads Library: advertiser, video, cover, countries, first and last shown and reach range | $0.006 |

### Transcripts (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [TikTok transcript](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What is said in a TikTok video: full text and timed segments; TikTok captions first, AI transcription for videos up to two minutes otherwise | $0.006 |

### Shop (8)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [TikTok Shop product search](https://feedmcp.com/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search TikTok Shop products by keyword: title, price, rating, review count, units sold, shop and image, by country, page by page | $0.006 |
| [TikTok Shop product](https://feedmcp.com/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One TikTok Shop product: title, description, images, price, list price, price and stock of each variant, units sold, rating, reviews, category, and the shop's rating, followers and total sales | $0.006 |
| [TikTok Shop product reviews](https://feedmcp.com/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A product's buyer reviews: text, stars, time, variant bought, images and verified purchase, about 10 a page, page by page | $0.006 |
| [TikTok Shop seller products](https://feedmcp.com/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A shop's products: title, price, rating, reviews, units sold and image, by best sellers or newest, 20 a page | $0.006 |
| [TikTok Shop best sellers](https://feedmcp.com/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Hot-selling products of one country store by total units sold, the whole list in one call (up to 50): rank, title, price, list price, units sold, rating, reviews, shop and image. Mexico, Japan and six Southeast Asian countries | $0.003 |
| [TikTok Shop category products](https://feedmcp.com/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Products in one TikTok Shop category: title, price, list price, units sold, rating, reviews, shop and image, by country store, 10–20 a page, page by page | $0.003 |
| [TikTok Shop categories](https://feedmcp.com/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Every first- and second-level TikTok Shop category, about 240: ID, English name, parent, link and image; the ID goes straight into the category products endpoint and is the same in every country store | $0.003 |
| [TikTok Shop creator](https://feedmcp.com/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | How a TikTok creator sells: followers, products in the showcase, total units sold, average views, the categories they sell in and bio | $0.003 |

### Trending (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [TikTok trending searches](https://feedmcp.com/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Today's trending search terms on TikTok | $0.003 |

## A typical use and its bill

The first 100 comments under one TikTok post: 20 a page, 5 pages, 5 × $0.003 = **$0.015**.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [TikTok MCP server guide](https://feedmcp.com/mcp/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What are people complaining about under this TikTok post? Top 20 by likes."
- "How did this TikTok account's last 10 posts do?"
- "What is trending on TikTok right now?"

## Step-by-step use cases

- [TikTok Search API for Commercial Products](https://feedmcp.com/tiktok-search-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [TikTok Comments API: Comments and Replies](https://feedmcp.com/tiktok-comments-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

## Questions

### How much does the TikTok API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a TikTok account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A video ID is the number after /video/ in a video link; an account is the username after @ (without the @); a TikTok Shop product is the number after /pdp/, a shop is shop.id in a product.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read TikTok?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Official API Pricing：Is the TikTok API Free? (2026) Display, Research & Commercial API Limits](https://feedmcp.com/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Compare：Best Douyin data API in 2026: the official open platform, third-party APIs, DIY scrapers and FeedMCP compared](https://feedmcp.com/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Compare：Hosted Social Media MCP Servers Compared (2026): FeedMCP vs SocialAPI, SocialCrawl, SocialTap & Apify](https://feedmcp.com/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Compare：Commercial TikTok Data APIs (2026): Alternatives to TikTok's Academic-Only Research API for Search, Trends, Comments & Shop](https://feedmcp.com/compare/tiktok-commercial-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Instagram Reels & TikTok Shop API in Python (2026): AI Transcripts, Hashtags & Verified Buyer Reviews](https://feedmcp.com/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can Claude or Cursor read TikTok videos, transcripts, comments, ads and TikTok Shop?](https://feedmcp.com/answers/can-claude-read-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export TikTok video comments to CSV for product research?](https://feedmcp.com/answers/export-tiktok-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/tiktok/](https://feedmcp.com/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
