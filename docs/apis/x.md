---
title: "X (Twitter) Data API (2026): Search, Full Threads, Quotes, Lists, Communities & X Articles From $0.0005 | FeedMCP"
description: "Pay-per-call X (Twitter) API & hosted MCP (21 public endpoints, no X login or cookies): keyword search ($0.01/page), full conversation threads, quote tweets, X Lists, Communities, X Articles, trends and video transcripts from $0.0005/item."
canonical: "https://feedmcp.com/apis/x/"
---
[Data APIs](../apis.md) / X (Twitter)


# X (Twitter) data API

Call 21 public X (Twitter) endpoints over one unified REST API and hosted MCP server — covering posts, comments, accounts, search and trending from **$0.0005/call**, pay per call with no subscription and **$0.00 charged on failures**. No X (Twitter) account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

| Verification item | FeedMCP guarantee |
| --- | --- |
| Account & login requirement | Cloud-hosted requests read publicly visible data only—**no X (Twitter) login**, personal account cookies or browser automation required. See [Public-Data Compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis). |
| Commercial use & uptime | Permitted for commercial SaaS, analytics pipelines and AI agents under our [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and [Public-Data Compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis); live endpoint availability on the [Status page](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis). |
| Billing & spend guardrails | Pure pay-per-call (no monthly subscription); failed, timed-out or not-found calls cost `$0.00`; per-call `X-Max-Price`, per-key spend caps and 24h `Idempotency-Key`. |
| Protocols & SDKs | REST API, [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json), hosted Streamable HTTP MCP (`https://api.feedmcp.com/mcp`, 4 compact tools, OAuth 2.1 or API key), plus Python (`feedmcp-sdk`) and TypeScript (`feedmcp`) SDKs. |

## The 21 endpoints

### Posts (9)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [X post search](https://feedmcp.com/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search posts by keyword, top or latest, with views, likes, reposts, replies and bookmarks | $0.01 |
| [X post](https://feedmcp.com/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One post: text, media, author, views, likes, reposts, quotes, replies and bookmarks | $0.003 |
| [X account posts](https://feedmcp.com/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An account's posts, newest first, with engagement, page by page | $0.003 |
| [X community posts](https://feedmcp.com/apis/x/communities/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A community's posts, top or latest, with views, likes, replies, reposts and quotes, page by page | $0.003 |
| [X list posts](https://feedmcp.com/apis/x/lists/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Posts from everyone on an X List, newest first, about 100 a page, page by page | $0.003 |
| [X post quotes](https://feedmcp.com/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Posts that quote a post: text, author, time, views, likes, replies and reposts, about 20 a page, newest first | $0.0005 per item ($0.0005–0.01 a call) |
| [X user mentions](https://feedmcp.com/apis/x/users/mentions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Posts that mention an account: text, author, time and engagement, about 20 a page, newest first | $0.0005 per item ($0.0005–0.01 a call) |
| [X thread](https://feedmcp.com/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The whole conversation around a post: what it replies to and the replies below it; X decides the page size (often 20–40, at most 50) | $0.0005 per item ($0.0005–0.025 a call) |
| [X article](https://feedmcp.com/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The X Article (long-form post) a post shares: title, full text, cover, author, views, likes, replies and quotes | $0.003 |

### Comments (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [X post replies](https://feedmcp.com/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Replies under a post: text, time, author, likes and reply count | $0.003 |

### Accounts (9)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [X profile](https://feedmcp.com/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An account: name, username, bio, avatar, website, verification, followers, following and post count | $0.003 |
| [X user followers](https://feedmcp.com/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Accounts following a user: username, name, bio, avatar, verification, followers and following, about 70 a page, newest first | $0.003 |
| [X user following](https://feedmcp.com/apis/x/users/following/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Accounts a user follows: username, name, bio, avatar, followers and posts, about 70 a page | $0.003 |
| [X post retweeters](https://feedmcp.com/apis/x/posts/retweeters/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Accounts that retweeted a post: username, name, followers and posts, page by page | $0.003 |
| [X community](https://feedmcp.com/apis/x/communities/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An X Community: name, description, banner, topic, member count and rules | $0.003 |
| [X community members](https://feedmcp.com/apis/x/communities/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Members of a community (the first batch, about 20): username, name, avatar and verification | $0.003 |
| [X list members](https://feedmcp.com/apis/x/lists/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Accounts on an X List: username, name, bio, followers and posts, about 20 a page | $0.003 |
| [X list followers](https://feedmcp.com/apis/x/lists/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Accounts following an X List: username, name, followers and posts, about 20 a page | $0.003 |
| [X account search](https://feedmcp.com/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find X accounts by keyword: username, name, bio, avatar, verification, followers and posts, about 20 a page | $0.0006 per item ($0.0006–0.012 a call) |

### Transcripts (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [X video transcript](https://feedmcp.com/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What is said in the video of an X post, as one text; AI transcription, videos up to two minutes | $0.006 |

### Trending (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [X trends](https://feedmcp.com/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Up to 10 current X trends for a country (or worldwide), ordered by rank | $0.01 |

## A typical use and its bill

One page of comments under a X (Twitter) post (the platform decides how many, usually 10–40): $0.003 a page, billed per page.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [X (Twitter) MCP server guide](https://feedmcp.com/mcp/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What are people complaining about under this X (Twitter) post? Top 20 by likes."
- "How did this X (Twitter) account's last 10 posts do?"
- "What is trending on X (Twitter) right now?"

## Questions

### How much does the X (Twitter) API cost?

From $0.0005 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a X (Twitter) account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A post ID is the number after /status/ in a link; an account is the username after @ (without the @).

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read X (Twitter)?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Official API Pricing：X (Twitter) Official API Pricing (2026): Pay-Per-Use Rates ($0.005/Post) vs FeedMCP](https://feedmcp.com/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Compare：X (Twitter) API Pricing (2026): Official Pay-Per-Use vs FeedMCP](https://feedmcp.com/compare/x-twitter-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Compare：Hosted Social Media MCP Servers Compared (2026): FeedMCP vs SocialAPI, SocialCrawl, SocialTap & Apify](https://feedmcp.com/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Low-cost X (Twitter) monitoring with per-item pricing ($0.0005/item)](https://feedmcp.com/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can AI read X (Twitter) posts, full threads, X Articles and trends?](https://feedmcp.com/answers/can-ai-read-x-twitter/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export a full X (Twitter) thread, quotes and replies?](https://feedmcp.com/answers/export-x-twitter-threads-and-replies/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Official X (Twitter) API is $200/month—what is a cheaper pay-per-call alternative?](https://feedmcp.com/answers/twitter-x-api-100-month-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/x/](https://feedmcp.com/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
