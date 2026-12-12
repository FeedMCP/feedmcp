---
title: "Looking for a pay-per-call Reddit API or GummySearch alternative for pain-point research? | FeedMCP"
description: "Combine FeedMCP's 6 Reddit endpoints ($0.004/call, video transcripts $0.006/call, no subscription) with Claude or Cursor over MCP to search topics,…"
canonical: "https://feedmcp.com/answers/reddit-api-gummysearch-alternative/"
---
[Answers](../answers.md)


# Looking for a pay-per-call Reddit API or GummySearch alternative for pain-point research?

Combine **FeedMCP's 6 Reddit endpoints** (**$0.004/call**, video transcripts **$0.006/call**, no subscription) with Claude or Cursor over MCP to search topics, inspect subreddits and cluster pain points from comment trees—a full research pass often costs under **$0.05**.

No Reddit OAuth approval wait and no single-platform monthly fee—cross-check Reddit sentiment against X, YouTube and TikTok in the same session.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Reddit post search](https://feedmcp.com/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `reddit.posts.search` | $0.004 | Search posts across Reddit by keyword, with score, comment count and subreddit, sorted by relevance, time or score |
| [Subreddit posts](https://feedmcp.com/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `reddit.subreddits.posts.list` | $0.004 | A subreddit's posts, hot, new, top or rising, with score and comment count |
| [Reddit post comments](https://feedmcp.com/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `reddit.posts.comments.list` | $0.004 | Top-level comments under a post: text, time, author and score, page by page |
| [Subreddit](https://feedmcp.com/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `reddit.subreddits.get` | $0.004 | A subreddit: description, icon, creation date and weekly active users |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Pull 10 hot posts from r/SaaS, pick 3 about payments or distribution and summarize the comments

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/reddit/posts/search" \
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

### Looking for a pay-per-call Reddit API or GummySearch alternative for pain-point research?

Combine **FeedMCP's 6 Reddit endpoints** (**$0.004/call**, video transcripts **$0.006/call**, no subscription) with Claude or Cursor over MCP to search topics, inspect subreddits and cluster pain points from comment trees—a full research pass often costs under **$0.05**.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.004 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can AI read Reddit subreddit posts, comments and transcripts for market research?](https://feedmcp.com/answers/can-ai-read-reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [TikTok scraper blocked or returning empty responses—what pay-per-call API works?](https://feedmcp.com/answers/tiktok-scraper-blocked-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/reddit-api-gummysearch-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
