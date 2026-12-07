---
title: "Xiaohongshu (RedNote) API (2026): 22 Endpoints, No Login | FeedMCP"
description: "No-cookie Xiaohongshu (RedNote) API with 22 endpoints: note search ($0.04), details, comments ($0.02) & 15 PGY creator analytics endpoints. Failures free; $0.10 trial."
canonical: "https://feedmcp.com/apis/xiaohongshu/"
---
[Data APIs](../apis.md) / Xiaohongshu (RedNote)


# Xiaohongshu (RedNote) data API

22 Xiaohongshu (RedNote) endpoints: posts, comments, accounts, search and trending, from $0.02 a call. Failures are free. No Xiaohongshu (RedNote) account needed.

## The 22 endpoints

### Posts (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Xiaohongshu note](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One note: title, text, tags, cover, author, and its likes, saves, comments and shares | $0.02 |
| [Xiaohongshu creator notes](https://feedmcp.com/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A creator's notes, newest first, page by page | $0.02 |
| [Xiaohongshu note search](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search notes by keyword, ordered by relevance, newest or most liked, within a time range | $0.04 |

### Comments (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Comments under a note: text, time, commenter, likes and reply count, page by page | $0.02 |
| [Xiaohongshu comment replies](https://feedmcp.com/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Replies under one Xiaohongshu comment: text, time, author and likes, page by page | $0.02 |

### Accounts (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Xiaohongshu creator profile](https://feedmcp.com/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A creator: name, RED ID, bio, avatar, followers, following and likes received | $0.02 |
| [Xiaohongshu account search](https://feedmcp.com/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find Xiaohongshu accounts by keyword: user ID, RED ID, name, bio, avatar, verification and followers, 20 a page | $0.02 |

### Creator marketing (PGY) (15)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [PGY blogger search](https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find Xiaohongshu bloggers on PGY by note content or name: followers, picture and video rates, read and engagement medians, cost per read, video completion and follower growth, 20 a page | $0.04 |
| [PGY blogger profile](https://feedmcp.com/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A blogger on PGY: name, RED ID, location, tags, followers, likes and saves, sponsored notes, picture and video rates and agency | $0.04 |
| [PGY blogger overview](https://feedmcp.com/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | PGY’s core figures for a blogger: impression, read and engagement medians, expected CPM, CPE and cost per read for pictures and videos, 30-day follower growth and response rate | $0.04 |
| [PGY blogger note performance](https://feedmcp.com/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | How a blogger’s notes did over 30 days: median impressions, reads, engagements, likes, saves, comments and shares, engagement rate, video completion, 3-second picture views and share of notes over 100 and 1,000 likes | $0.04 |
| [PGY blogger daily figures](https://feedmcp.com/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A blogger’s impressions, reads, engagements, CPM, CPE and CPV for each of the last 30 days | $0.04 |
| [PGY blogger follower profile](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Who follows a blogger: gender, age, province, city, device and interests, with shares | $0.04 |
| [PGY blogger follower quality](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A blogger’s followers over 30 days: gained, active, engaged, reading and paying followers, with rates | $0.04 |
| [PGY blogger follower history](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A blogger’s follower count for each of the last 30 days | $0.04 |
| [PGY blogger notes](https://feedmcp.com/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Eight of a blogger’s notes (newest, most read or most engaged) with PGY’s impressions, reads, engagements and saves, plus the brand behind sponsored ones | $0.04 |
| [PGY similar bloggers](https://feedmcp.com/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Bloggers PGY recommends as similar: followers and picture and video rates, 4 a page | $0.04 |
| [PGY note figures](https://feedmcp.com/apis/xiaohongshu/pgy/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The figures PGY shows a brand for one note: title, text, impressions, reads, likes, saves, comments and shares | $0.04 |
| [PGY trending notes](https://feedmcp.com/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | PGY’s content square boards (Xiaohongshu hot, product seeding, e-commerce, PGY collaborations and more), over the last 3–30 days, with reads, likes, saves and comments | $0.04 |
| [PGY keyword overview](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A keyword on Xiaohongshu over 30 days: search index, notes, creators, impressions, reads and engagements, with change on the previous period | $0.04 |
| [PGY keyword daily index](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A keyword’s search index, notes, creators, impressions, reads and engagements for each day of about the last three months | $0.04 |
| [PGY related keywords](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What people search on Xiaohongshu before and after a keyword, with each word’s search index, for topic ideas | $0.04 |

## A typical use and its bill

One page of comments under a Xiaohongshu (RedNote) post (the platform decides how many, usually 10–40): $0.02 a page, billed per page.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Xiaohongshu (RedNote) MCP server guide](https://feedmcp.com/mcp/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What are people complaining about under this Xiaohongshu (RedNote) post? Top 20 by likes."
- "How did this Xiaohongshu (RedNote) account's last 10 posts do?"
- "What is trending on Xiaohongshu (RedNote) right now?"

## Questions

### How much does the Xiaohongshu (RedNote) API cost?

From $0.02 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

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
- [Guide：Xiaohongshu (RedNote) API in Python (2026): No Cookies](https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to use TikHub-style Douyin, Xiaohongshu and TikTok endpoints in Claude or Cursor via a hosted MCP server?](https://feedmcp.com/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Can ChatGPT read Xiaohongshu (RedNote) notes and comments?](https://feedmcp.com/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I let Claude or Cursor read Xiaohongshu notes, comments and PGY data?](https://feedmcp.com/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I batch export Xiaohongshu comments and replies to CSV or Excel?](https://feedmcp.com/answers/export-xiaohongshu-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/xiaohongshu/](https://feedmcp.com/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
