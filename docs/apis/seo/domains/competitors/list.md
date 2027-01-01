---
title: "Organic competitors of a website API: $0.0465 a call | FeedMCP"
description: "Up to 50 websites that rank on Google for the same keywords as yours: shared keywords, average position, all their ranking keywords, estimated monthly traffic and its ad value, by country. $0.0465 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/seo/domains/competitors/list/"
---
[Data APIs](../../../../apis.md) / [SEO Keywords & Backlinks](../../../seo.md)


# Organic competitors of a website API

Up to 50 websites that rank on Google for the same keywords as yours: shared keywords, average position, all their ranking keywords, estimated monthly traffic and its ad value, by country.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/seo/domains/competitors/list` |
| ID | `seo.domains.competitors.list` |
| Price | **$0.0465** / call |
| Returns | A page of Website objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Ordered by shared keywords, so sites that rank for everything, such as YouTube and Reddit, come first; drop them when you read the list. No data gives an empty list, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `domain` | string | yes | Main domain of a website, such as nike.com, or a link from it; not a subdomain |
| `country` | string | no | Google figures for which country or region, a two-letter uppercase code; 94 are covered, mainland China is not; default `US` |
| `language` | string | no | Searches in which language, a two-letter lowercase code such as en or de; leave it out for the main language of the country |

## Returned fields

`data.items` is a list of Website objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `rank` | number | Position: for similar sites 1 is the most similar; competitors and referring domains keep the order returned |
| `id` | string | Domain; pass it to the other website endpoints |
| `platform` | string | Where the figures come from: similarweb, ahrefs, semrush or seo |
| `url` | string | Link to the site |
| `metrics.monthly_traffic` | number \| null | Monthly organic search traffic (estimate) |
| `metrics.keywords` | number \| null | Keywords it ranks for on Google |
| `metrics.shared_keywords` | number \| null | Keywords both websites rank for |
| `metrics.average_position` | number \| null | Average position of this website on the shared keywords |
| `metrics.traffic_value_usd` | number \| null | What that organic traffic would cost in ads each month, in US dollars |

## When you are charged

$0.0465 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=seo.domains.competitors.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/seo/domains/competitors/list?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/seo/domains/competitors/list",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/seo/domains/competitors/list?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "seo.domains.competitors.list",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.0465"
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
        "platform": "seo",
        "url": "https://example.org",
        "metrics": {
          "shared_keywords": 3200,
          "average_position": 11.5,
          "keywords": 54000,
          "monthly_traffic": 210000,
          "traffic_value_usd": 90000
        }
      },
      {
        "rank": 2,
        "id": "example.net",
        "platform": "seo",
        "url": "https://example.net",
        "metrics": {
          "shared_keywords": 2300,
          "average_position": 12.5,
          "keywords": 54000,
          "monthly_traffic": 210000,
          "traffic_value_usd": 90000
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
    "endpoint": "seo.domains.competitors.list",
    "platform": "seo",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0465",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other SEO Keywords & Backlinks endpoints

- [Keywords a website ranks for](https://feedmcp.com/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.1008
- [Top pages of a website](https://feedmcp.com/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0698
- [Keyword gap with a competitor](https://feedmcp.com/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0543
- [Backlinks in detail](https://feedmcp.com/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0775
- [Referring domains of a website](https://feedmcp.com/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.062
- [Anchor text of a website](https://feedmcp.com/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.062
- [Keyword volume and difficulty in bulk](https://feedmcp.com/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0698
- [Long-tail keyword suggestions](https://feedmcp.com/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0698
- [AI prompt volume](https://feedmcp.com/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0558

## Questions

### How much does the Organic competitors of a website endpoint cost?

$0.0465 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

For a website pass its main domain, such as nike.com, not a subdomain; for keywords pass the keywords, with country to pick the country.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `seo.domains.competitors.list`.

---

HTML version: https://feedmcp.com/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/seo/domains/competitors/list/](https://feedmcp.com/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
