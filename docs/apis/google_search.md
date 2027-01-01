---
title: "Google Search API (SERP API): Rankings, People Also Ask & Search Volume | FeedMCP"
description: "Google search results API & hosted MCP: organic rankings by country, language and device, up to 30 results a call and down to position 100, plus People Also Ask, related searches and bulk search volume. No Google account, no captchas, pay per call, $0.10 trial."
canonical: "https://feedmcp.com/apis/google_search/"
---
[Data APIs](../apis.md) / Google Search


# Google Search API: rankings, related questions and search volume

Pass a keyword and get its organic Google results: position, title, address and snippet, by country, language and device. You can also get the People Also Ask questions and related searches, or the search volume of up to 1,000 keywords at once. Use it to track rankings, watch competitors and find topics. From **$0.003 a call**, pay per call, **failed calls are free**.

## The 3 endpoints

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Google search results](https://feedmcp.com/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Organic Google results for a keyword: position, title, address, snippet, site name and date, by country, language, device and time range. 10 to 30 in one call and up to position 100 page by page. Use it to check rankings and watch competitors | $0.003 |
| [Google related questions and searches](https://feedmcp.com/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The People Also Ask questions and related searches on the Google results page for a keyword, by country, language and device. Use them for FAQs, topics and long-tail keywords | $0.003 |
| [Google keyword search volume in bulk](https://feedmcp.com/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | US monthly Google search volume for up to 1,000 keywords in one call, with the last 12 months. One price per call, so more keywords cost less each; for up to 100, seo.keywords.metrics.list is cheaper and adds difficulty and bids | $0.2511 |

## How to call it

```bash
curl -G "https://api.feedmcp.com/v1/google_search/results/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "keyword=best running shoes"
```

The [endpoint page](https://feedmcp.com/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) lists every field it returns.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Google Search MCP server guide](https://feedmcp.com/mcp/google_search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "List the top 30 Google results for running shoes in the US, with site and title."
- "Where does my website rank for "wireless earbuds" in the US, the UK and Germany?"
- "Collect the questions people ask around "robot vacuum" and turn them into an FAQ outline."
- "Which new pages on Google mentioned this brand in the past week?"

## Questions

### What does it cost?

From $0.003 a call; each endpoint has its own price, listed above. Bad parameters, platform errors and timeouts are free. A lookup that finds no data is still charged for Google keyword search volume in bulk. New accounts get trial credit, no card needed.

### Do I need a Google account or API key?

No. A FeedMCP API key is all you need.

### How deep can I go?

The first call can return the top 30 for the same price as the top 10. After that each page has about 10, down to around position 100.

### Are ads, maps and AI Overviews included?

No, organic results only. For AI Overviews and the sites they cite, use Google AI Overview in the [AI answer endpoints](https://feedmcp.com/apis/ai_answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

### What timeout should I set?

60 seconds. Most calls take a few seconds to twenty; a few take longer.

---

HTML version: https://feedmcp.com/apis/google_search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/google_search/](https://feedmcp.com/apis/google_search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
