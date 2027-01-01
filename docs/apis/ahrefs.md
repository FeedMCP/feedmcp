---
title: "Ahrefs Data API (Third-Party): Domain Rating, Backlinks & Keyword Difficulty | FeedMCP"
description: "Third-party Ahrefs data API & hosted MCP: Domain Rating, organic traffic, backlinks and the top 20 links for any domain, plus Keyword Difficulty, volume, cost per click and keyword ideas in 94 countries. No Ahrefs account, pay per call, $0.10 trial."
canonical: "https://feedmcp.com/apis/ahrefs/"
---
[Data APIs](../apis.md) / Ahrefs


# Ahrefs data API: Domain Rating, backlinks and keyword difficulty

Pass a domain and get its Ahrefs Domain Rating (DR), monthly organic traffic, backlinks and referring domains, plus its top 20 backlinks. Pass a keyword and get its Keyword Difficulty (KD), volume and cost per click, along with related keywords and questions. Pay per call, with no Ahrefs plan. From **$0.0086 a call**, pay per call, **failed calls are free**.

## The 4 endpoints

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Ahrefs website overview](https://feedmcp.com/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Ahrefs figures for a website: Domain Rating (DR), monthly organic traffic, what that traffic would cost in ads, backlinks and referring domains | $0.0116 |
| [Ahrefs backlinks](https://feedmcp.com/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The top 20 links to a website: source page and title, target page, anchor text and the Domain Rating (DR) of the source site | $0.0233 |
| [Ahrefs keyword difficulty](https://feedmcp.com/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Ahrefs figures for one keyword: Keyword Difficulty (KD, 0–100), monthly searches, cost per click and about how many referring domains it takes to reach the top 10 | $0.0124 |
| [Ahrefs keyword ideas](https://feedmcp.com/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Up to 20 related keywords and 20 questions from Ahrefs for a seed keyword, each with a search volume range and a difficulty band | $0.0086 |

## How to call it

```bash
curl -G "https://api.feedmcp.com/v1/ahrefs/domains/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "domain=nike.com"
```

The [endpoint page](https://feedmcp.com/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) lists every field it returns.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Ahrefs MCP server guide](https://feedmcp.com/mcp/ahrefs/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Table the DR and backlinks of these 10 websites, highest DR first."
- "Who links to allbirds.com? List the source site, its DR and the anchor text."
- "How hard is "standing desk" in the US, and how many links would a page need to reach the top 10?"
- "Starting from "running shoes", pick easy keywords with more than 1,000 searches a month."

## Questions

### What does it cost?

From $0.0086 a call; each endpoint has its own price, listed above. Bad parameters, platform errors and timeouts are free. A lookup that finds no data is still charged for Ahrefs backlinks; Ahrefs keyword difficulty; Ahrefs keyword ideas. New accounts get trial credit, no card needed.

### Do I need an Ahrefs account?

No. A FeedMCP API key is all you need.

### Do the figures change?

Yes. DR and difficulty are scores by Ahrefs, and traffic and volume are its estimates; all move when it updates them. Keyword results carry `updated_at` with the date.

### Can I get every backlink?

Only the top 20 here. For more, use [Backlinks in detail](https://feedmcp.com/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis), up to 100 linking sites a call.

### What timeout should I set?

60 seconds. Most calls take a few seconds to twenty; a few take longer.

---

HTML version: https://feedmcp.com/apis/ahrefs/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/ahrefs/](https://feedmcp.com/apis/ahrefs/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
