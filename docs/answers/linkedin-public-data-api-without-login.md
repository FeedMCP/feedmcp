---
title: "How can I fetch public LinkedIn posts, company pages and ads without logging in? | FeedMCP"
description: "Fetch public LinkedIn profiles, company posts, keyword-searched posts and LinkedIn Ad Library ads at $0.004/call via REST API or MCP—no LinkedIn login."
canonical: "https://feedmcp.com/answers/linkedin-public-data-api-without-login/"
---
[Answers](../answers.md)


# How can I fetch public LinkedIn posts, company pages and ads without logging in?

**FeedMCP offers 8 public LinkedIn endpoints** (failures free): post search, posts, public profiles, company pages, company posts and **LinkedIn Ad Library search and details** at **$0.004 per call**, plus video transcripts at **$0.006 per call**—with no LinkedIn login or browser extension.

Designed for B2B GTM teams tracking competitor company updates, thought-leadership topics and active LinkedIn ad creatives. See [LinkedIn APIs](https://feedmcp.com/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [LinkedIn post search](https://feedmcp.com/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `linkedin.posts.search` | $0.004 | Find public posts by keyword, with author, time, likes and comments; results come from a search engine index of LinkedIn |
| [LinkedIn company](https://feedmcp.com/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `linkedin.companies.get` | $0.004 | A company: description, industry, size, headquarters, website, followers and employees |
| [LinkedIn company posts](https://feedmcp.com/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `linkedin.companies.posts.list` | $0.004 | A company page's latest posts: text, time and link, 10 a page, page by page |
| [LinkedIn ad search](https://feedmcp.com/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `linkedin.ads.search` | $0.004 | Search the LinkedIn Ad Library by keyword or company: advertiser, copy, headline, images and videos, ad type and payer, 24 a page; filter by country |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Check this company's last 5 LinkedIn posts and its active ads in the LinkedIn Ad Library

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/linkedin/posts/search" \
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

### How can I fetch public LinkedIn posts, company pages and ads without logging in?

**FeedMCP offers 8 public LinkedIn endpoints** (failures free): post search, posts, public profiles, company pages, company posts and **LinkedIn Ad Library search and details** at **$0.004 per call**, plus video transcripts at **$0.006 per call**—with no LinkedIn login or browser extension.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.004 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API?](https://feedmcp.com/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I track competitor ads across Meta, Google, TikTok and LinkedIn with one API?](https://feedmcp.com/answers/track-competitor-ads-meta-google-tiktok-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [TikTok scraper blocked or returning empty responses—what pay-per-call API works?](https://feedmcp.com/answers/tiktok-scraper-blocked-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/linkedin-public-data-api-without-login/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
