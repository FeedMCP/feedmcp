---
title: "Similarweb similar sites API: $0.003 a call | FeedMCP"
description: "Up to 20 websites most like a given one: domain, similarity, monthly visits, category, rank in its main country and description. Use it to find competitors. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/similarweb/sites/similar/list/"
---
[Data APIs](../../../../apis.md) / [Similarweb](../../../similarweb.md)


# Similarweb similar sites API

Up to 20 websites most like a given one: domain, similarity, monthly visits, category, rank in its main country and description. Use it to find competitors.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/similarweb/sites/similar/list` |
| ID | `similarweb.sites.similar.list` |
| Price | **$0.003** / call |
| Returns | A page of Website objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Visits here come from a different estimate than the traffic overview, so compare them only within this list. Small sites often have no similar sites; that returns 404 and is free.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `domain` | string | yes | Domain of the website, such as nike.com; a link from the site works too. Subdomains are measured on their own; a leading www. is dropped |

## Returned fields

`data.items` is a list of Website objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `rank` | number | Position: for similar sites 1 is the most similar; competitors and referring domains keep the order returned |
| `id` | string | Domain; pass it to the other website endpoints |
| `platform` | string | Where the figures come from: similarweb, ahrefs, semrush or seo |
| `url` | string | Link to the site |
| `name` | string \| null | Company or site name (null for similar sites) |
| `description` | string \| null | Description of the site |
| `category` | string \| null | Category, such as lifestyle/fashion_and_apparel |
| `similarity` | number \| null | How similar it is, 0–1 |
| `metrics.monthly_visits` | number \| null | Visits in a month (estimate) |
| `metrics.country_rank` | number \| null | Rank in the country with most of its visits |

## When you are charged

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=similarweb.sites.similar.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/similarweb/sites/similar/list?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/similarweb/sites/similar/list",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/similarweb/sites/similar/list?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "similarweb.sites.similar.list",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.003"
}
```

## Response

The data below is made up; the shape is the real one.

```json
{
  "code": "ok",
  "request_id": "req_7Qm2kXb9TzLp",
  "data": {
    "items": [
      {
        "rank": 1,
        "id": "example.org",
        "platform": "similarweb",
        "url": "https://example.org",
        "name": null,
        "description": "Tents, backpacks and hiking boots.",
        "category": "sports/climbing_and_hiking",
        "similarity": 0.8,
        "metrics": {
          "monthly_visits": 800000,
          "country_rank": 5000
        }
      },
      {
        "rank": 2,
        "id": "example.net",
        "platform": "similarweb",
        "url": "https://example.net",
        "name": null,
        "description": "Tents, backpacks and hiking boots.",
        "category": "sports/climbing_and_hiking",
        "similarity": 0.7,
        "metrics": {
          "monthly_visits": 600000,
          "country_rank": 6000
        }
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "similarweb.sites.similar.list",
    "platform": "similarweb",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.003",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Similarweb endpoints

- [Similarweb website traffic](https://feedmcp.com/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Similarweb website audience](https://feedmcp.com/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the Similarweb similar sites endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

Pass the domain of a website, such as nike.com; any link from the site works too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `similarweb.sites.similar.list`.

---

HTML version: https://feedmcp.com/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/similarweb/sites/similar/list/](https://feedmcp.com/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
