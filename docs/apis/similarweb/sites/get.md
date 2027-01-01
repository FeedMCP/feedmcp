---
title: "Similarweb website traffic API: $0.006 a call | FeedMCP"
description: "Traffic estimate for a website: monthly visits, bounce rate, pages per visit, average visit time, global and country rank, top five countries, top three traffic sources, social sources, top search keywords, similar sites and company details. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/similarweb/sites/get/"
---
[Data APIs](../../../apis.md) / [Similarweb](../../similarweb.md)


# Similarweb website traffic API

Traffic estimate for a website: monthly visits, bounce rate, pages per visit, average visit time, global and country rank, top five countries, top three traffic sources, social sources, top search keywords, similar sites and company details.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/similarweb/sites/get` |
| ID | `similarweb.sites.get` |
| Price | **$0.006** / call |
| Returns | One Website object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> All figures are Similarweb estimates for the month in `month`. Usually 10–15 seconds, so set a 60-second timeout. `traffic_sources` lists the top three, and usually only the share of the first is public. Sites without data and domains that do not exist return 404, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `domain` | string | yes | Domain of the website, such as nike.com; a link from the site works too. Subdomains are measured on their own; a leading www. is dropped |

## Returned fields

`data.item` is one Website object, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Domain; pass it to the other website endpoints |
| `platform` | string | Where the figures come from: similarweb, ahrefs, semrush or seo |
| `url` | string | Link to the site |
| `name` | string \| null | Company or site name (null for similar sites) |
| `description` | string \| null | Description of the site |
| `category` | string \| null | Category, such as lifestyle/fashion_and_apparel |
| `month` | string \| null | Month the figures are for, YYYY-MM |
| `metrics.monthly_visits` | number \| null | Visits in a month (estimate) |
| `metrics.bounce_rate` | number \| null | Bounce rate, 0–1: share of visits that see a single page |
| `metrics.pages_per_visit` | number \| null | Pages per visit |
| `metrics.avg_visit_seconds` | number \| null | Average visit in seconds |
| `metrics.global_rank` | number \| null | Global rank |
| `metrics.country_rank` | number \| null | Rank in the country with most of its visits |
| `metrics.category_rank` | number \| null | Rank in its category |
| `top_countries` | {country, share}[] | Countries with the most visits and their share (0–1) |
| `traffic_sources` | {source, share}[] | Top three traffic sources, largest first: direct, organic, paid, referrals, social_organic, mail, gen_ai and so on. Usually only the share of the first is public; the others are null |
| `social_sources` | {name, share}[] | Share of each platform in its social traffic (0–1) |
| `top_keywords` | string[] | Search keywords that bring the most traffic |
| `similar_sites` | string[] | Domains of similar sites, up to 10 |
| `company` | object \| null | Company: name, founded, employees_min and employees_max, country and city |

## When you are charged

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=similarweb.sites.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/similarweb/sites/get?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/similarweb/sites/get",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/similarweb/sites/get?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "similarweb.sites.get",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.006"
}
```

## Response

The data below is made up; the shape is the real one.

```json
{
  "code": "ok",
  "request_id": "req_7Qm2kXb9TzLp",
  "data": {
    "item": {
      "id": "example.com",
      "platform": "similarweb",
      "url": "https://example.com",
      "name": "Example Outdoor",
      "description": "Outdoor gear and clothing for hiking, camping and climbing.",
      "category": "sports/climbing_and_hiking",
      "month": "2026-11",
      "metrics": {
        "monthly_visits": 1234567,
        "bounce_rate": 0.4,
        "pages_per_visit": 4.5,
        "avg_visit_seconds": 150,
        "global_rank": 12000,
        "country_rank": 3400,
        "category_rank": 56
      },
      "top_countries": [
        {
          "country": "US",
          "share": 0.6
        },
        {
          "country": "CA",
          "share": 0.12
        }
      ],
      "traffic_sources": [
        {
          "source": "direct",
          "share": 0.35
        },
        {
          "source": "organic",
          "share": null
        },
        {
          "source": "social_organic",
          "share": null
        }
      ],
      "social_sources": [
        {
          "name": "YouTube",
          "share": 0.5
        },
        {
          "name": "Facebook",
          "share": 0.3
        }
      ],
      "top_keywords": [
        "hiking backpack",
        "camping tent"
      ],
      "similar_sites": [
        "example.org",
        "example.net"
      ],
      "company": {
        "name": "Example Outdoor",
        "founded": 2012,
        "employees_min": 51,
        "employees_max": 200,
        "country": "US",
        "city": "Denver"
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "similarweb.sites.get",
    "platform": "similarweb",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.006",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Similarweb endpoints

- [Similarweb similar sites](https://feedmcp.com/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Similarweb website audience](https://feedmcp.com/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the Similarweb website traffic endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

Pass the domain of a website, such as nike.com; any link from the site works too.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `similarweb.sites.get`.

---

HTML version: https://feedmcp.com/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/similarweb/sites/get/](https://feedmcp.com/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
