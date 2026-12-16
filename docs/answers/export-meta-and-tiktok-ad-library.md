---
title: "How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API? | FeedMCP"
description: "FeedMCP unifies Meta Ad Library, Google Ads Transparency, LinkedIn Ad Library and TikTok Ads Library (11 endpoints total) into one ad schema at $0.006 per…"
canonical: "https://feedmcp.com/answers/export-meta-and-tiktok-ad-library/"
---
[Answers](../answers.md)


# How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API?

FeedMCP unifies **Meta Ad Library, Google Ads Transparency, LinkedIn Ad Library and TikTok Ads Library** (11 endpoints total) into one `ad` schema at **$0.006 per call**, including video ad transcription via `meta.ads.transcript.get` (**$0.006**).

Track competitor ad copy, active duration and creative hooks across all four ad libraries with one key and one schema. See our [competitor ad monitoring guide](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Meta ad search](https://feedmcp.com/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `meta.ads.search` | $0.006 | Search the Meta Ad Library (Facebook, Instagram and Meta's other apps) by keyword: advertiser, copy, images and videos, landing page, run dates and placements, 30 a page |
| [Meta ad transcript](https://feedmcp.com/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `meta.ads.transcript.get` | $0.006 | What is said in a Meta Ad Library video ad, as one text; captions first, AI transcription for videos up to two minutes otherwise |
| [Google advertiser ads](https://feedmcp.com/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `google.advertisers.ads.list` | $0.006 | An advertiser's ads in the Google Ads Transparency Center: format (text, image, video), first and last shown, preview, 40 a page; filter by country and format |
| [LinkedIn ad search](https://feedmcp.com/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `linkedin.ads.search` | $0.006 | Search the LinkedIn Ad Library by keyword or company: advertiser, copy, headline, images and videos, ad type and payer, 24 a page; filter by country |
| [TikTok ad search](https://feedmcp.com/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.ads.search` | $0.006 | Search TikTok's public Ads Library (ads shown in Europe) by keyword or advertiser: advertiser, copy, video, first and last shown, reach range, 12 a page |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Search Meta Ad Library and TikTok Ads Library for active "AI note taker" ads and summarize the top 10 hooks

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/meta/ads/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.006"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.006 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API?

FeedMCP unifies **Meta Ad Library, Google Ads Transparency, LinkedIn Ad Library and TikTok Ads Library** (11 endpoints total) into one `ad` schema at **$0.006 per call**, including video ad transcription via `meta.ads.transcript.get` (**$0.006**).

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.006 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How do I track competitor ads across Meta, Google, TikTok and LinkedIn with one API?](https://feedmcp.com/answers/track-competitor-ads-meta-google-tiktok-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export TikTok video comments to CSV for product research?](https://feedmcp.com/answers/export-tiktok-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export TikTok Shop product listings and buyer reviews via API?](https://feedmcp.com/answers/export-tiktok-shop-products-and-reviews/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
