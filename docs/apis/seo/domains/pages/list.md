---
title: "Top pages of a website API: $0.0698 a call | FeedMCP"
description: "Which pages of a website get traffic from Google: the 100 that rank for the most keywords, each with estimated monthly traffic, its ad value, keywords in the top 3 and top 10, and keywords gained, up and down, by country. $0.0698 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/seo/domains/pages/list/"
---
[Data APIs](../../../../apis.md) / [SEO Keywords & Backlinks](../../../seo.md)


# Top pages of a website API

Which pages of a website get traffic from Google: the 100 that rank for the most keywords, each with estimated monthly traffic, its ad value, keywords in the top 3 and top 10, and keywords gained, up and down, by country.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/seo/domains/pages/list` |
| ID | `seo.domains.pages.list` |
| Price | **$0.0698** / call |
| Returns | A page of Page of a website objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Ordered by number of ranking keywords, not by traffic; sort by `metrics.monthly_traffic` for the busiest pages. Pages on subdomains are included. No further pages. A lookup that finds no data is still charged.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `domain` | string | yes | Main domain of a website, such as nike.com, or a link from it; not a subdomain |
| `country` | string | no | Google figures for which country or region, a two-letter uppercase code; 94 are covered, mainland China is not; default `US` |
| `language` | string | no | Searches in which language, a two-letter lowercase code such as en or de; leave it out for the main language of the country |

## Returned fields

`data.items` is a list of Page of a website objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `id / url` | string | Address of the page |
| `platform` | string | Always seo |
| `metrics.monthly_traffic` | number \| null | Estimated monthly visits from organic Google search |
| `metrics.traffic_value_usd` | number \| null | What that traffic would cost in ads each month, in US dollars |
| `metrics.keywords` | number \| null | Keywords the page ranks for |
| `metrics.keywords_top_3 / keywords_top_10` | number \| null | Keywords in the top 3 and the top 10 |
| `metrics.keywords_new / keywords_up / keywords_down` | number \| null | Keywords that are new, moved up or moved down |

## When you are charged

$0.0698 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=seo.domains.pages.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/seo/domains/pages/list?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/seo/domains/pages/list",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/seo/domains/pages/list?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "seo.domains.pages.list",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.0698"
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
        "platform": "seo",
        "id": "https://example.com/backpacks",
        "url": "https://example.com/backpacks",
        "metrics": {
          "monthly_traffic": 8000,
          "traffic_value_usd": 4000,
          "keywords": 900,
          "keywords_top_3": 12,
          "keywords_top_10": 80,
          "keywords_new": 30,
          "keywords_up": 120,
          "keywords_down": 90
        }
      },
      {
        "platform": "seo",
        "id": "https://example.com/tents",
        "url": "https://example.com/tents",
        "metrics": {
          "monthly_traffic": 5000,
          "traffic_value_usd": 3000,
          "keywords": 900,
          "keywords_top_3": 12,
          "keywords_top_10": 80,
          "keywords_new": 30,
          "keywords_up": 120,
          "keywords_down": 90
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
    "endpoint": "seo.domains.pages.list",
    "platform": "seo",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0698",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other SEO Keywords & Backlinks endpoints

- [Keywords a website ranks for](https://feedmcp.com/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.1008
- [Organic competitors of a website](https://feedmcp.com/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0465
- [Keyword gap with a competitor](https://feedmcp.com/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0543
- [Backlinks in detail](https://feedmcp.com/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0775
- [Referring domains of a website](https://feedmcp.com/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.062
- [Anchor text of a website](https://feedmcp.com/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.062
- [Keyword volume and difficulty in bulk](https://feedmcp.com/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0698
- [Long-tail keyword suggestions](https://feedmcp.com/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0698
- [AI prompt volume](https://feedmcp.com/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0558

## Questions

### How much does the Top pages of a website endpoint cost?

$0.0698 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

For a website pass its main domain, such as nike.com, not a subdomain; for keywords pass the keywords, with country to pick the country.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `seo.domains.pages.list`.

---

HTML version: https://feedmcp.com/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/seo/domains/pages/list/](https://feedmcp.com/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
