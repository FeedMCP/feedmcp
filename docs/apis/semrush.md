---
title: "Semrush Data API (Third-Party): Authority Score, Organic Traffic & Keyword Data | FeedMCP"
description: "Third-party Semrush data API & hosted MCP: Authority Score, organic and paid traffic, ranking keywords, backlinks and top keywords for any domain, plus volume, difficulty, CPC, intent and related keywords in 100 countries. No Semrush account, pay per call, $0.10 trial."
canonical: "https://feedmcp.com/apis/semrush/"
---
[Data APIs](../apis.md) / Semrush


# Semrush data API: website overview and keywords

Pass a domain and get its Semrush Authority Score, monthly organic and paid traffic, ranking keywords, backlinks and the 10 keywords that bring the most traffic. Pass a keyword and get its volume, difficulty, cost per click and intent, with up to 60 related keywords and questions. 100 countries are covered. From **$0.0124 a call**, pay per call, **failed calls are free**.

## The 2 endpoints

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Semrush website overview](https://feedmcp.com/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Semrush figures for a website: Authority Score, monthly organic traffic and ranking keywords, traffic value, paid traffic, backlinks, referring domains, AI visibility and the 10 keywords that bring the most traffic, by country | $0.0124 |
| [Semrush keyword overview](https://feedmcp.com/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Semrush figures for one keyword: monthly searches, difficulty, cost per click, ad competition and intent, plus up to 30 related keywords and 30 questions, each with volume and difficulty, by country | $0.0124 |

## How to call it

```bash
curl -G "https://api.feedmcp.com/v1/semrush/domains/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "domain=nike.com"
```

The [endpoint page](https://feedmcp.com/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) lists every field it returns.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Semrush MCP server guide](https://feedmcp.com/mcp/semrush/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Compare nike.com, adidas.com and puma.com in the US: organic traffic, ranking keywords and Authority Score."
- "Which keywords bring this website its traffic, and where does it rank for each?"
- "How many searches does "air fryer" get in the UK, how hard is it, and what do people ask about it?"
- "Which of these five competitors buy search ads, and about how much do they spend a month?"

## Questions

### What does it cost?

From $0.0124 a call; each endpoint has its own price, listed above. Bad parameters, platform errors and timeouts are free. A lookup that finds no data is still charged for Semrush website overview. New accounts get trial credit, no card needed.

### Do I need a Semrush account?

No. A FeedMCP API key is all you need.

### Is the traffic worldwide?

No, it is for the one country in `country`, the US by default; call once per country to compare. Authority Score and backlinks are worldwide.

### Why do the figures differ from Ahrefs?

Each makes its own estimate in its own way. When you compare websites, use figures from one of them.

### What timeout should I set?

60 seconds. Most calls take a few seconds to twenty; a few take longer.

---

HTML version: https://feedmcp.com/apis/semrush/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/semrush/](https://feedmcp.com/apis/semrush/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
