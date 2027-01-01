---
title: "Similarweb Website Traffic API (2026): Monthly Visits, Sources, Similar Sites & Audience | FeedMCP"
description: "Third-party Similarweb data API & hosted MCP: monthly visits, bounce rate, global and country rank, top countries, traffic sources and keywords for any domain, up to 20 similar sites, and visitor age and gender. No Similarweb account; no data, no charge; $0.10 trial."
canonical: "https://feedmcp.com/apis/similarweb/"
---
[Data APIs](../apis.md) / Similarweb


# Similarweb website traffic API

Pass a domain and get its monthly visits, bounce rate, ranks, top countries, traffic sources and top search keywords, plus similar sites and the gender, age and interests of its visitors. Use it to size up competitors, find new ones and vet partner sites. Figures are Similarweb estimates. From **$0.003 a call**, pay per call, **no data, no charge**.

## The 3 endpoints

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Similarweb website traffic](https://feedmcp.com/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Traffic estimate for a website: monthly visits, bounce rate, pages per visit, average visit time, global and country rank, top five countries, top three traffic sources, social sources, top search keywords, similar sites and company details | $0.006 |
| [Similarweb similar sites](https://feedmcp.com/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Up to 20 websites most like a given one: domain, similarity, monthly visits, category, rank in its main country and description. Use it to find competitors | $0.003 |
| [Similarweb website audience](https://feedmcp.com/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Who visits a website: gender split, age groups, the categories, topics and sites they also visit, and how its search traffic splits into organic and paid | $0.006 |

## How to call it

```bash
curl -G "https://api.feedmcp.com/v1/similarweb/sites/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "domain=nike.com"
```

The [endpoint page](https://feedmcp.com/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) lists every field it returns.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Similarweb MCP server guide](https://feedmcp.com/mcp/similarweb/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Table the monthly visits, bounce rate and top five countries of nike.com, adidas.com and puma.com."
- "Find the 20 sites most like this one and sort them by monthly visits."
- "How old are the visitors of this site, how do they split by gender, and which other sites do they visit?"
- "Which of these 10 stores get more than 100,000 visits a month?"

## Questions

### What does it cost?

From $0.003 a call; each endpoint has its own price, listed above. No data, bad parameters, platform errors and timeouts are free. New accounts get trial credit, no card needed.

### Do I need a Similarweb account?

No. A FeedMCP API key is all you need.

### How often is the data updated?

Monthly; `month` in the response says which month the figures are for.

### Does it cover small sites?

Most have a visit estimate. Very small sites may lack similar sites or age data; that returns 404 and is free.

### What timeout should I set?

60 seconds. Most calls take a few seconds to twenty; a few take longer.

---

HTML version: https://feedmcp.com/apis/similarweb/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/similarweb/](https://feedmcp.com/apis/similarweb/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
