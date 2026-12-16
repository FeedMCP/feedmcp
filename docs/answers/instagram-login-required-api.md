---
title: "Instagram requires login and Graph API is restricted—how do I fetch public posts & Reels? | FeedMCP"
description: "Instagram's official Graph API mainly restricts access to your own connected business accounts. FeedMCP provides 9 login-free public Instagram endpoints:…"
canonical: "https://feedmcp.com/answers/instagram-login-required-api/"
---
[Answers](../answers.md)


# Instagram requires login and Graph API is restricted—how do I fetch public posts & Reels?

Instagram's official Graph API mainly restricts access to your own connected business accounts. **FeedMCP** provides **9 login-free public Instagram endpoints**: profiles at **$0.003/call**, posts, comments, hashtags and Reels search at **$0.006/call**, account search at **$0.006/call**, and video transcripts at **$0.006/call**, failures free.

Zero burner accounts and zero ban risk. Call via REST or MCP for brand tracking and influencer discovery.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Instagram profile](https://feedmcp.com/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `instagram.users.get` | $0.003 | An account: name, username, bio, avatar, link, verification, followers and following |
| [Instagram account posts](https://feedmcp.com/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `instagram.users.posts.list` | $0.006 | An account's posts and reels, newest first, page by page |
| [Instagram reels search](https://feedmcp.com/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `instagram.reels.search` | $0.006 | Search reels by keyword, with plays, likes, comments and shares |
| [Instagram post comments](https://feedmcp.com/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `instagram.posts.comments.list` | $0.006 | Comments under a post: text, time, commenter, likes and replies, newest or most popular first |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Check the follower count and last 10 posts of this public Instagram account

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/instagram/users/get" \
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

### Instagram requires login and Graph API is restricted—how do I fetch public posts & Reels?

Instagram's official Graph API mainly restricts access to your own connected business accounts. **FeedMCP** provides **9 login-free public Instagram endpoints**: profiles at **$0.003/call**, posts, comments, hashtags and Reels search at **$0.006/call**, account search at **$0.006/call**, and video transcripts at **$0.006/call**, failures free.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.003 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can AI read Instagram posts, Reels and comments without logging in?](https://feedmcp.com/answers/can-ai-read-instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can I export posts and comments from a public Instagram account?](https://feedmcp.com/answers/export-instagram-posts-and-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [TikTok scraper blocked or returning empty responses—what pay-per-call API works?](https://feedmcp.com/answers/tiktok-scraper-blocked-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/instagram-login-required-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
