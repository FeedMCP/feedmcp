---
title: "Xiaohongshu (RedNote) Data API (2026): Search Notes, Comments, Likes & PGY | FeedMCP"
description: "No-cookie Xiaohongshu (RedNote) API with 25 endpoints: keyword note search ($0.04), details, likes/collects, paginated comments & replies ($0.03) 15 PGY creator endpoints, plus shop products and reviews. $0.00 on failure; $0.10 free trial."
canonical: "https://feedmcp.com/apis/xiaohongshu/"
---
[Data APIs](../apis.md) / Xiaohongshu (RedNote)


# Xiaohongshu (RedNote) data API

Call 25 public Xiaohongshu (RedNote) endpoints over one unified REST API and hosted MCP server — covering posts, comments, accounts, shop products, search and trending from **$0.0086/call**, pay per call with no subscription and **$0.00 charged on failures**. No Xiaohongshu (RedNote) account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 25 endpoints

### Posts (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Xiaohongshu note](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One note: title, text, tags, cover, author, and its likes, saves, comments and shares | $0.03 ($0.07 / $0.10 on automatic fallback) |
| [Xiaohongshu creator notes](https://feedmcp.com/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A creator's notes, newest first, page by page | $0.03 |
| [Xiaohongshu note search](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search notes by keyword, ordered by relevance, newest or most liked, within a time range | $0.04 ($0.05 / $0.07 / $0.09 / $0.10 / $0.12 on automatic fallback) |

### Comments (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Comments under a note: text, time, commenter, likes and reply count, page by page | $0.03 ($0.07 / $0.10 on automatic fallback) |
| [Xiaohongshu comment replies](https://feedmcp.com/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Replies under one Xiaohongshu comment: text, time, author and likes, page by page | $0.03 |

### Accounts (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Xiaohongshu creator profile](https://feedmcp.com/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A creator: name, RED ID, bio, avatar, followers, following and likes received | $0.03 |
| [Xiaohongshu account search](https://feedmcp.com/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find Xiaohongshu accounts by keyword: user ID, RED ID, name, bio, avatar, verification and followers, 20 a page | $0.03 |

### Creator marketing (PGY) (15)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [PGY blogger search](https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find Xiaohongshu bloggers on PGY by note content or name: followers, picture and video rates, read and engagement medians, cost per read, video completion and follower growth, 20 a page | $0.06 |
| [PGY blogger profile](https://feedmcp.com/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A blogger on PGY: name, RED ID, location, tags, followers, likes and saves, sponsored notes, picture and video rates and agency | $0.06 |
| [PGY blogger overview](https://feedmcp.com/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | PGY’s core figures for a blogger: impression, read and engagement medians, expected CPM, CPE and cost per read for pictures and videos, 30-day follower growth and response rate | $0.06 |
| [PGY blogger note performance](https://feedmcp.com/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | How a blogger’s notes did over 30 days: median impressions, reads, engagements, likes, saves, comments and shares, engagement rate, video completion, 3-second picture views and share of notes over 100 and 1,000 likes | $0.06 |
| [PGY blogger daily figures](https://feedmcp.com/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A blogger’s impressions, reads, engagements, CPM, CPE and CPV for each of the last 30 days | $0.06 |
| [PGY blogger follower profile](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Who follows a blogger: gender, age, province, city, device and interests, with shares | $0.06 |
| [PGY blogger follower quality](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A blogger’s followers over 30 days: gained, active, engaged, reading and paying followers, with rates | $0.06 |
| [PGY blogger follower history](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A blogger’s follower count for each of the last 30 days | $0.06 |
| [PGY blogger notes](https://feedmcp.com/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Eight of a blogger’s notes (newest, most read or most engaged) with PGY’s impressions, reads, engagements and saves, plus the brand behind sponsored ones | $0.06 |
| [PGY similar bloggers](https://feedmcp.com/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Bloggers PGY recommends as similar: followers and picture and video rates, 4 a page | $0.06 |
| [PGY note figures](https://feedmcp.com/apis/xiaohongshu/pgy/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The figures PGY shows a brand for one note: title, text, impressions, reads, likes, saves, comments and shares | $0.06 |
| [PGY trending notes](https://feedmcp.com/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | PGY’s content square boards (Xiaohongshu hot, product seeding, e-commerce, PGY collaborations and more), over the last 3–30 days, with reads, likes, saves and comments | $0.06 |
| [PGY keyword overview](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A keyword on Xiaohongshu over 30 days: search index, notes, creators, impressions, reads and engagements, with change on the previous period | $0.06 |
| [PGY keyword daily index](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A keyword’s search index, notes, creators, impressions, reads and engagements for each day of about the last three months | $0.06 |
| [PGY related keywords](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What people search on Xiaohongshu before and after a keyword, with each word’s search index, for topic ideas. Niche words may have none; an empty list is not charged | $0.06 |

### Shop (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Xiaohongshu shop product search](https://feedmcp.com/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search products in the Xiaohongshu (RedNote) shop: title, price, list price, units sold, stock, shop and image, about 20 a page, page by page | $0.025 |
| [Xiaohongshu shop product](https://feedmcp.com/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One Xiaohongshu shop product: title, price, list price, units sold, price and availability of each variant, attributes, images, promotions, and the shop's rating and total sales | $0.025 |
| [Xiaohongshu product reviews](https://feedmcp.com/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A Xiaohongshu product's buyer reviews: text, stars, date, variant bought, photos, impression tags, likes and replies, 20 a page, page by page | $0.0086 |

## A typical use and its bill

One page of comments under a Xiaohongshu (RedNote) post (the platform decides how many, usually 10–40): $0.03 ($0.07 / $0.10 on automatic fallback) a page, billed per page.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Xiaohongshu (RedNote) MCP server guide](https://feedmcp.com/mcp/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What are people complaining about under this Xiaohongshu (RedNote) post? Top 20 by likes."
- "How did this Xiaohongshu (RedNote) account's last 10 posts do?"
- "What is trending on Xiaohongshu (RedNote) right now?"

## Questions

### How much does the Xiaohongshu (RedNote) API cost?

From $0.0086 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Xiaohongshu (RedNote) account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A note ID is the part after /explore/ in a note link; a share link (xhslink.com) works too.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Xiaohongshu (RedNote)?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Official API Pricing：Is There an Official Xiaohongshu (RedNote) API? (2026) Open Platform, PGY & Pricing](https://feedmcp.com/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Compare：Xiaohongshu (RedNote) data API options compared: Official vs Scrapers vs SaaS vs FeedMCP](https://feedmcp.com/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Xiaohongshu (RedNote) API in Python (2026): No Cookies](https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)](https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [No API Key Needed: Connect ChatGPT or Claude to Xiaohongshu & Douyin via OAuth MCP (2026)](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Can ChatGPT read Xiaohongshu (RedNote) notes and comments? (OAuth MCP, no API key)](https://feedmcp.com/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I let Claude or Cursor read Xiaohongshu notes, comments and PGY data?](https://feedmcp.com/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/xiaohongshu/](https://feedmcp.com/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
