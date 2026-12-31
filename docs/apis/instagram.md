---
title: "Instagram Public Data API (2026): Search Reels, Hashtag Posts, Profiles, Comments & Transcripts | FeedMCP"
description: "Public Instagram API & hosted MCP (9 endpoints from $0.003/call, no creator OAuth grant or Instagram login needed): keyword Reels search, hashtag posts, public creator profiles & metrics, paginated comments & replies, and Reel transcripts."
canonical: "https://feedmcp.com/apis/instagram/"
---
[Data APIs](../apis.md) / Instagram


# Instagram data API

Call 9 public Instagram endpoints over one unified REST API and hosted MCP server — covering posts, comments, accounts and search from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No Instagram account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

| Verification item | FeedMCP guarantee |
| --- | --- |
| Account & login requirement | Cloud-hosted requests read publicly visible data only—**no Instagram login**, session cookies or OAuth grant from the creators/brands you track. See [Public-Data Compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis). |
| Commercial use & uptime | Permitted for commercial SaaS, analytics pipelines and AI agents under our [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and [Public-Data Compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis); live endpoint availability on the [Status page](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis). |
| Billing & spend guardrails | Pure pay-per-call (no monthly subscription); failed, timed-out or not-found calls cost `$0.00`; per-call `X-Max-Price`, per-key spend caps and 24h `Idempotency-Key`. |
| Protocols & SDKs | REST API, [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json), hosted Streamable HTTP MCP (`https://api.feedmcp.com/mcp`, 4 compact tools, OAuth 2.1 or API key), plus Python (`feedmcp-sdk`) and TypeScript (`feedmcp`) SDKs. |

## The 9 endpoints

### Posts (4)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Instagram account posts](https://feedmcp.com/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An account's posts and reels, newest first, page by page | $0.006 |
| [Instagram post](https://feedmcp.com/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One post or reel: caption, cover, author, likes, comments, reposts and plays | $0.006 |
| [Instagram hashtag posts](https://feedmcp.com/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Top or recent posts under a hashtag, page by page | $0.006 |
| [Instagram reels search](https://feedmcp.com/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search reels by keyword, with plays, likes, comments and shares | $0.006 |

### Comments (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Instagram post comments](https://feedmcp.com/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Comments under a post: text, time, commenter, likes and replies, newest or most popular first | $0.006 |
| [Instagram comment replies](https://feedmcp.com/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Replies under one Instagram comment: text, time, author and likes, page by page | $0.006 |

### Accounts (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Instagram profile](https://feedmcp.com/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An account: name, username, bio, avatar, link, verification, followers and following | $0.003 |
| [Instagram account search](https://feedmcp.com/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find Instagram accounts by keyword: username, name, avatar, verification and whether private, about 50 in one go, no further pages | $0.006 |

### Transcripts (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Instagram transcript](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What is said in an Instagram reel or video post: full text and timed segments; AI transcription, videos up to two minutes | $0.006 |

## A typical use and its bill

One page of comments under a Instagram post (the platform decides how many, usually 10–40): $0.006 a page, billed per page.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Instagram MCP server guide](https://feedmcp.com/mcp/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What are people complaining about under this Instagram post? Top 20 by likes."
- "How did this Instagram account's last 10 posts do?"
- "Search Instagram for camping gear and give me the 10 posts with the most engagement."

## Step-by-step use cases

- [Instagram Reels Search API](https://feedmcp.com/instagram-reels-search-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Instagram Comments API: Comments and Replies](https://feedmcp.com/instagram-comments-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

## Questions

### How much does the Instagram API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need an Instagram account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A post is the shortcode after /p/ or /reel/, or the link itself; accounts take the username (without the @).

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Instagram?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Official API Pricing：Is the Instagram Graph API Free? (2026) Rate Limits, 30-Hashtag Cap & Pricing](https://feedmcp.com/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Compare：Hosted Social Media MCP Servers Compared (2026): FeedMCP vs SocialAPI, SocialCrawl, SocialTap & Apify](https://feedmcp.com/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Compare：Public Instagram Reels, Hashtag & Comment APIs Without Creator OAuth (2026): FeedMCP vs StoriesFly, Bridgly & EnsembleData](https://feedmcp.com/compare/instagram-public-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Instagram Reels & TikTok Shop API in Python (2026): AI Transcripts, Hashtags & Verified Buyer Reviews](https://feedmcp.com/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can AI read Instagram posts, Reels and comments without logging in?](https://feedmcp.com/answers/can-ai-read-instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can I export posts and comments from a public Instagram account?](https://feedmcp.com/answers/export-instagram-posts-and-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Instagram requires login and Graph API is restricted—how do I fetch public posts & Reels?](https://feedmcp.com/answers/instagram-login-required-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/instagram/](https://feedmcp.com/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
