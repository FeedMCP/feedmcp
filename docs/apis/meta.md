---
title: "Meta Ad Library API: 5 endpoints, pay per call | FeedMCP"
description: "Meta Ad Library data API: advertisers, ads and search, from $0.004 a call."
canonical: "https://feedmcp.com/apis/meta/"
---
[Data APIs](../apis.md) / Meta Ad Library


# Meta Ad Library data API

Call 5 public Meta Ad Library endpoints over one unified REST API and hosted MCP server — covering advertisers, ads and search from **$0.004/call**, pay per call with no subscription and **$0.00 charged on failures**. No Meta Ad Library account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 5 endpoints

### Advertisers (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Meta advertiser search](https://feedmcp.com/apis/meta/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find advertisers (Facebook pages) by name: page ID, name, category, likes, verification and linked Instagram, up to 15 | $0.004 |

### Ads (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Meta ad search](https://feedmcp.com/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search the Meta Ad Library (Facebook, Instagram and Meta's other apps) by keyword: advertiser, copy, images and videos, landing page, run dates and placements, 30 a page | $0.004 |
| [Meta advertiser ads](https://feedmcp.com/apis/meta/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An advertiser's (a Facebook page's) ads in the Meta Ad Library: copy, images and videos, landing page, run dates and placements, 30 a page | $0.004 |
| [Meta ad](https://feedmcp.com/apis/meta/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One ad in the Meta Ad Library: advertiser, copy, headline, images and videos, landing page, run dates, placements and whether it is still running | $0.004 |

### Transcripts (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Meta ad transcript](https://feedmcp.com/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What is said in a Meta Ad Library video ad, as one text; captions first, AI transcription for videos up to two minutes otherwise | $0.006 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Meta Ad Library MCP server guide](https://feedmcp.com/mcp/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What ads has Nike been running on Meta Ad Library? Pick the top 10 and sum up the copy patterns."
- "Search Meta Ad Library for camping tent ads and group them by advertiser."
- "How long has this ad been running, and where?"

## Questions

### How much does the Meta Ad Library API cost?

From $0.004 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Meta Ad Library account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

An ad is the number after id= in a library link; an advertiser is its Facebook page ID (advertiser.id in an ad, or use the advertiser search).

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Meta Ad Library?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Guide：Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API?](https://feedmcp.com/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I track competitor ads across Meta, Google, TikTok and LinkedIn with one API?](https://feedmcp.com/answers/track-competitor-ads-meta-google-tiktok-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/meta/](https://feedmcp.com/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
