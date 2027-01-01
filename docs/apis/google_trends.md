---
title: "Google Trends API (2026): Interest Over Time, Trending Searches, Regions & Related Queries | FeedMCP"
description: "Third-party Google Trends API & hosted MCP: interest over time since 2004, keyword comparison, trending searches in 52 countries and regions, interest by country or state, top and rising related queries, and autocomplete. Pay per call; $0.10 trial."
canonical: "https://feedmcp.com/apis/google_trends/"
---
[Data APIs](../apis.md) / Google Trends


# Google Trends API: interest over time, trending searches, related queries and autocomplete

See how interest in a keyword has moved since 2004, compare keywords on one scale, find where it is searched most and what else people search for, and get trending searches and autocomplete for a country. Use it to spot seasons, find topics and long-tail keywords, and see which countries want a product. From **$0.003 a call**, pay per call, **failed calls are free**.

## The 6 endpoints

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Google Trends interest over time](https://feedmcp.com/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | How interest in a keyword moves over time on a scale of 0 to 100, from the past hour back to 2004, by country. Use it to spot seasons and see whether a keyword is rising or falling | $0.0062 |
| [Google Trends comparison](https://feedmcp.com/apis/google_trends/keywords/compare/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Compare search interest in 2 to 5 keywords on one scale: a series for each, where 100 is the highest point of any of them, from the past hour back to 2004, by country | $0.0062 |
| [Google autocomplete suggestions](https://feedmcp.com/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What Google suggests in the search box as you type a keyword, up to 10, for web, images, news, YouTube or shopping search, by country and language. Use it to find long-tail keywords | $0.003 |
| [Google trending searches](https://feedmcp.com/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The 10 searches rising on Google right now in a country or region: approximate volume, when it started and the related news with links, in 52 countries and regions | $0.003 |
| [Google Trends interest by region](https://feedmcp.com/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Which countries search for a keyword most, or which states and provinces once you pick a country; pass up to five keywords to see which one each place searches more. From the past day to five years | $0.003 |
| [Google Trends related queries](https://feedmcp.com/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What people who search for a keyword also search for: up to 25 top queries with relative interest and up to 25 rising ones with their growth, by country, period and search type. Use it to find new keywords and topics | $0.003 |

## How to call it

```bash
curl -G "https://api.feedmcp.com/v1/google_trends/keywords/history/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "keyword=running shoes"
```

The [endpoint page](https://feedmcp.com/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) lists every field it returns.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Google Trends MCP server guide](https://feedmcp.com/mcp/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "How has interest in "air fryer" moved over five years, and which months peak?"
- "What is trending on Google in the US, Japan and Germany right now, and which news is behind it?"
- "Which countries search for "labubu" most, and which related queries grew fastest this year?"
- "Start from "wireless earbuds", collect 50 long-tail keywords and group them by buying intent."
- "Is ChatGPT or Gemini searched more in each US state?"

## Questions

### What does it cost?

From $0.003 a call; each endpoint has its own price, listed above. Bad parameters, platform errors and timeouts are free. A lookup that finds no data is still charged for Google Trends interest over time; Google Trends comparison. New accounts get trial credit, no card needed.

### Do I need a Google account or API key?

No. A FeedMCP API key is all you need.

### Is interest the same as search volume?

No. Interest over time, by region and related queries use a relative scale from 0 to 100, where the highest is 100. Trending searches come with an approximate volume, such as 2000+. For actual searches, use [Keyword volume and difficulty](https://feedmcp.com/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

### Which countries are covered?

Trending searches cover 52 countries and regions; interest by region and related queries cover 61, or the whole world. The list is in the `country` parameter of each endpoint.

### What timeout should I set?

60 seconds. Most calls take a few seconds to twenty; a few take longer.

---

HTML version: https://feedmcp.com/apis/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/google_trends/](https://feedmcp.com/apis/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
