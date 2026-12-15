---
title: "Reddit Data API (2026): Sitewide Keyword Search, Subreddit Hot/Rising Feeds, Comments & Video Transcripts | FeedMCP"
description: "Self-serve pay-per-call Reddit API & hosted MCP (6 endpoints at $0.004–$0.006/call, no monthly minimum): sitewide keyword search, subreddit hot/new/top/rising posts, post comments and Reddit video transcripts. Failed calls free; $0.10 trial."
canonical: "https://feedmcp.com/apis/reddit/"
---
[Data APIs](../apis.md) / Reddit


# Reddit data API

Call 6 public Reddit endpoints over one unified REST API and hosted MCP server — covering posts, comments, accounts and search from **$0.004/call**, pay per call with no subscription and **$0.00 charged on failures**. No Reddit account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

| Verification item | FeedMCP guarantee |
| --- | --- |
| Account & login requirement | Cloud-hosted requests read publicly visible data only—**no Reddit login**, personal account cookies or browser automation required. See [Public-Data Compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis). |
| Commercial use & uptime | Permitted for commercial SaaS, analytics pipelines and AI agents under our [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and [Public-Data Compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis); live endpoint availability on the [Status page](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis). |
| Billing & spend guardrails | Pure pay-per-call (no monthly subscription); failed, timed-out or not-found calls cost `$0.00`; per-call `X-Max-Price`, per-key spend caps and 24h `Idempotency-Key`. |
| Protocols & SDKs | REST API, [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json), hosted Streamable HTTP MCP (`https://api.feedmcp.com/mcp`, 4 compact tools, OAuth 2.1 or API key), plus Python (`feedmcp-sdk`) and TypeScript (`feedmcp`) SDKs. |

## The 6 endpoints

### Posts (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Reddit post search](https://feedmcp.com/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search posts across Reddit by keyword, with score, comment count and subreddit, sorted by relevance, time or score | $0.004 |
| [Subreddit posts](https://feedmcp.com/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A subreddit's posts, hot, new, top or rising, with score and comment count | $0.004 |
| [Reddit post](https://feedmcp.com/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One post: title, body, author, subreddit, score, upvote ratio and comment count | $0.004 |

### Comments (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Reddit post comments](https://feedmcp.com/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Top-level comments under a post: text, time, author and score, page by page | $0.004 |

### Accounts (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Subreddit](https://feedmcp.com/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A subreddit: description, icon, creation date and weekly active users | $0.004 |

### Transcripts (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Reddit video transcript](https://feedmcp.com/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What is said in the video of a Reddit post, as one text; uses the captions Reddit makes for videos it hosts | $0.006 |

## A typical use and its bill

One page of comments under a Reddit post (the platform decides how many, usually 10–40): $0.004 a page, billed per page.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Reddit MCP server guide](https://feedmcp.com/mcp/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What are people complaining about under this Reddit post? Top 20 by likes."
- "How did this Reddit account's last 10 posts do?"
- "Search Reddit for camping gear and give me the 10 posts with the most engagement."

## Questions

### How much does the Reddit API cost?

From $0.004 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Reddit account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A subreddit is the name after r/ (without r/); a post is its link or the short ID after /comments/.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Reddit?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Official API Pricing：Is the Reddit API Free? (2026) 100 QPM Limits, $0.24/1k Pricing & Access Rules](https://feedmcp.com/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Compare：Hosted Social Media MCP Servers Compared (2026): FeedMCP vs SocialAPI, SocialCrawl, SocialTap & Apify](https://feedmcp.com/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Reddit Data API in Python (2026): Self-Serve Keyword Search, Subreddit Rising Feeds & Comments](https://feedmcp.com/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can AI read Reddit subreddit posts, comments and transcripts for market research?](https://feedmcp.com/answers/can-ai-read-reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Looking for a pay-per-call Reddit API or GummySearch alternative for pain-point research?](https://feedmcp.com/answers/reddit-api-gummysearch-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/reddit/](https://feedmcp.com/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
