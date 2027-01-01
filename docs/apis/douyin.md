---
title: "Douyin Data API (2026): Keyword Video Search, Comments, Views & Xingtu | FeedMCP"
description: "Third-party Douyin API (31 endpoints, no cookies or a_bogus signing): keyword video search ($0.03), video metrics, paginated comments & replies, profiles and hot search ($0.003), Xingtu rates, Ocean Engine Index and shop product search. $0.10 free trial."
canonical: "https://feedmcp.com/apis/douyin/"
---
[Data APIs](../apis.md) / Douyin


# Douyin data API

Call 31 public Douyin endpoints over one unified REST API and hosted MCP server — covering posts, comments, accounts, shop products, search and trending from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No Douyin account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 31 endpoints

### Posts (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Douyin video](https://feedmcp.com/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One video: caption, hashtags, cover, length, author, and its plays, likes, comments, shares and saves | $0.003 |
| [Douyin account videos](https://feedmcp.com/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An account's videos, newest first, page by page | $0.003 |
| [Douyin video search](https://feedmcp.com/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search videos by keyword, ordered by relevance, most liked or newest, within a time range | $0.03 |

### Comments (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Douyin video comments](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Comments under a video: text, time, commenter, likes and reply count, page by page | $0.003 |
| [Douyin comment replies](https://feedmcp.com/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Replies under one Douyin comment: text, time, author and likes, page by page | $0.003 |

### Accounts (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Douyin account](https://feedmcp.com/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An account: name, handle, bio, avatar, verification, followers, following, videos and likes received | $0.003 |
| [Douyin account search](https://feedmcp.com/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find Douyin accounts by keyword: sec_user_id, name, avatar, followers, likes and videos, 30 a page | $0.003 |

### Creator marketing (Xingtu) (12)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Douyin account to Xingtu ID](https://feedmcp.com/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Look up a Douyin account's Xingtu creator ID by its sec_user_id or profile link; every Xingtu endpoint takes that ID | $0.003 |
| [Xingtu creator search](https://feedmcp.com/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search Xingtu creators by name or content: followers, rates, expected views, interaction and completion rates, CPM and star index, 20 a page, with follower filters | $0.006 |
| [Xingtu creator profile](https://feedmcp.com/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A Xingtu creator: name, avatar, gender, location, followers, content tags and the linked Douyin account | $0.006 ($0.07 on automatic fallback) |
| [Xingtu creator rates](https://feedmcp.com/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What a creator charges on Xingtu for each kind of work (integrated, custom, short drama, co-creation), with list price and settlement, in CNY | $0.06 |
| [Xingtu creator follower profile](https://feedmcp.com/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Who follows a creator: gender, age, province, city, city tier, device, interests and Douyin's eight consumer groups, with counts and shares | $0.006 |
| [Xingtu creator viewer profile](https://feedmcp.com/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Who watches a creator's videos: gender, age, region, city tier, device, interests and consumer groups | $0.006 |
| [Xingtu creator performance](https://feedmcp.com/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A creator's recent videos: median views, average likes, comments and shares, interaction and completion rates, average watch time, expected CPM and CPE | $0.006 ($0.15 on automatic fallback) |
| [Xingtu creator cost estimate](https://feedmcp.com/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Xingtu's estimated views, CPM and CPE for a creator (21-60s and 60s+ videos, CNY) | $0.01 |
| [Xingtu creator content mix](https://feedmcp.com/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What a creator's recent videos are about: count and share per content type | $0.006 |
| [Xingtu creator videos](https://feedmcp.com/apis/douyin/xingtu/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A creator's videos with the views, likes, comments, completion and interaction rates Xingtu shows, 20 a page | $0.006 |
| [Xingtu similar creators](https://feedmcp.com/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Creators Xingtu recommends as similar in content: followers, expected views, star index and CPM | $0.003 |
| [Xingtu video report](https://feedmcp.com/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Xingtu's figures for one Douyin video: views, likes, comments, shares, saves, completion and interaction rates and length | $0.006 |

### Ocean Engine index (9)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Douyin keyword index](https://feedmcp.com/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Daily composite and search index of 1–5 keywords on Douyin, the last 30 days by default, optionally by province. Only keywords Douyin Index tracks have data; rare long-tail words have none | $0.01 |
| [Douyin related keywords](https://feedmcp.com/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The words most related to a keyword on Douyin for a week: rank, search index and change in relevance. Only keywords Douyin Index tracks have data; rare long-tail words have none | $0.003 |
| [Douyin keyword audience](https://feedmcp.com/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Who searches and watches a keyword on Douyin: age, gender, province, city, city tier and interests, with share and TGI | $0.003 |
| [Douyin live topics](https://feedmcp.com/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Ocean Engine’s live topic board or fastest-rising board, about 30 entries: topic, heat index and category | $0.003 |
| [Douyin high-index videos](https://feedmcp.com/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | High-index Douyin videos Ocean Engine puts forward for a keyword: caption, author, likes, index and length, optionally only low-follower hits or high completion, follow or like rates | $0.003 |
| [Douyin creator core figures](https://feedmcp.com/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A creator’s average daily likes, new followers, shares and comments over 7 and 30 days, with the change on the previous period | $0.003 |
| [Douyin creator audience (Ocean Engine)](https://feedmcp.com/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A creator’s followers by gender, age, province, city, city tier, device brand, device price and interest, with share and TGI | $0.003 |
| [Douyin creator top videos](https://feedmcp.com/apis/douyin/index/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A creator’s top videos over up to 30 days, by likes, comments, shares, new followers, index or newest, 12 per ranking | $0.003 |
| [Douyin account daily figures](https://feedmcp.com/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A Douyin account’s new likes, videos, comments or shares for each recent day | $0.003 |

### Shop (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Douyin shop product](https://feedmcp.com/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One Douyin shop product: title, price, list price, units sold, variant options, attributes, images, shipping, guarantees and shop | $0.025 |
| [Douyin shop product search](https://feedmcp.com/apis/douyin/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search Douyin shop products by keyword: title, price, image, shop and search position, plus sales in the last 30 days, positive-review rate and category when the platform gives them. First page only, about 10–30 products | $0.0124 |

### Trending (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Douyin trending list](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The Douyin trending list right now: rank, heat and label | $0.003 |

## A typical use and its bill

The first 100 comments under one Douyin post: 20 a page, 5 pages, 5 × $0.003 = **$0.015**.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Douyin MCP server guide](https://feedmcp.com/mcp/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What are people complaining about under this Douyin post? Top 20 by likes."
- "How did this Douyin account's last 10 posts do?"
- "What is trending on Douyin right now?"

## Questions

### How much does the Douyin API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Douyin account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A video ID is the number after /video/; an account is the sec_user_id after /user/, not the Douyin handle.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Douyin?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Compare：Best Douyin data API in 2026: the official open platform, third-party APIs, DIY scrapers and FeedMCP compared](https://feedmcp.com/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Does Douyin Have an API? Python Guide to Search Videos, Views & Comments (2026)](https://feedmcp.com/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)](https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [No API Key Needed: Connect ChatGPT or Claude to Xiaohongshu & Douyin via OAuth MCP (2026)](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can an AI agent read Douyin videos, comments, trends and Xingtu data?](https://feedmcp.com/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can I export Douyin video comments cheaply for feedback analysis?](https://feedmcp.com/answers/export-douyin-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/douyin/](https://feedmcp.com/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
