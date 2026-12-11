---
title: "Google Ads Transparency API: 3 endpoints, pay per call | FeedMCP"
description: "Google Ads Transparency data API: advertisers, ads and search, from $0.004 a call."
canonical: "https://feedmcp.com/apis/google/"
---
[Data APIs](../apis.md) / Google Ads Transparency


# Google Ads Transparency data API

Call 3 public Google Ads Transparency endpoints over one unified REST API and hosted MCP server — covering advertisers, ads and search from **$0.004/call**, pay per call with no subscription and **$0.00 charged on failures**. No Google Ads Transparency account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 3 endpoints

### Advertisers (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Google advertiser search](https://feedmcp.com/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find advertisers in the Google Ads Transparency Center by name: advertiser ID, name, country and roughly how many ads, up to 10 | $0.004 |

### Ads (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Google advertiser ads](https://feedmcp.com/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An advertiser's ads in the Google Ads Transparency Center: format (text, image, video), first and last shown, preview, 40 a page; filter by country and format | $0.004 |
| [Google ad](https://feedmcp.com/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One ad in the Google Ads Transparency Center: headline, description, image, format, countries and first and last shown | $0.004 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Google Ads Transparency MCP server guide](https://feedmcp.com/mcp/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What ads has Nike been running on Google Ads Transparency? Pick the top 10 and sum up the copy patterns."
- "Search Google Ads Transparency for camping tent ads and group them by advertiser."
- "How long has this ad been running, and where?"

## Questions

### How much does the Google Ads Transparency API cost?

From $0.004 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Google Ads Transparency account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

An advertiser is the AR… ID (find it with the advertiser search) or its domain; an ad is its link or "AR…/CR…".

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Google Ads Transparency?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Guide：Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API?](https://feedmcp.com/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I track competitor ads across Meta, Google, TikTok and LinkedIn with one API?](https://feedmcp.com/answers/track-competitor-ads-meta-google-tiktok-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/google/](https://feedmcp.com/apis/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
