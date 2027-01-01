---
title: "Keywords a website ranks for API: $0.1008 a call | FeedMCP"
description: "The keywords a website ranks for on Google, those that bring the most traffic first: position, ranking page, estimated traffic, search volume, difficulty, cost per click and intent, by country, 100 a page, page by page. $0.1008 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/seo/domains/keywords/list/"
---
[Data APIs](../../../../apis.md) / [SEO Keywords & Backlinks](../../../seo.md)


# Keywords a website ranks for API

The keywords a website ranks for on Google, those that bring the most traffic first: position, ranking page, estimated traffic, search volume, difficulty, cost per click and intent, by country, 100 a page, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/seo/domains/keywords/list` |
| ID | `seo.domains.keywords.list` |
| Price | **$0.1008** / call |
| Returns | A page of Keyword objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 100 a page; go on with `page.next_cursor`. Each page is charged on its own, and a cursor is valid for an hour. Traffic is estimated from position and volume. A lookup that finds no data is still charged.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `domain` | string | yes | Main domain of a website, such as nike.com, or a link from it; not a subdomain |
| `country` | string | no | Google figures for which country or region, a two-letter uppercase code; 94 are covered, mainland China is not; default `US` |
| `language` | string | no | Searches in which language, a two-letter lowercase code such as en or de; leave it out for the main language of the country |
| `cursor` | string | no | Pagination cursor. Leave it out for the first page; pass page.next_cursor for the next. Each page is billed on its own |

## Returned fields

`data.items` is a list of Keyword objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `keyword` | string | The keyword |
| `platform` | string | Where the figures come from: ahrefs, semrush, google_search or seo |
| `country` | string \| null | Country the figures are for, a two-letter code |
| `volume` | number \| null | Searches in a month; null when there is no figure |
| `difficulty` | number \| null | Difficulty, 0–100; higher is harder to rank in the top 10 |
| `cpc_usd` | number \| null | Cost per click of a search ad, in US dollars |
| `intents` | string[] | Search intent: informational, navigational, commercial or transactional |
| `position` | number \| null | Organic position of the website you asked about; null when it does not rank |
| `absolute_position` | number \| null | Position counting ads, images and everything else |
| `url` | string \| null | The page that ranks |
| `monthly_traffic` | number \| null | Visits the keyword brings each month (estimate) |
| `updated_at` | string \| null | When the figures were updated, ISO 8601 |

## When you are charged

$0.1008 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=seo.domains.keywords.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/seo/domains/keywords/list?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/seo/domains/keywords/list",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/seo/domains/keywords/list?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "seo.domains.keywords.list",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.1008"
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
        "keyword": "hiking backpack",
        "country": "US",
        "position": 1,
        "absolute_position": 2,
        "url": "https://example.com/hiking-backpack",
        "monthly_traffic": 5200,
        "volume": 40000,
        "difficulty": 40,
        "cpc_usd": 0.9,
        "intents": [
          "commercial"
        ],
        "updated_at": "2025-11-18T00:00:00.000Z"
      },
      {
        "platform": "seo",
        "keyword": "camping tent",
        "country": "US",
        "position": 2,
        "absolute_position": 3,
        "url": "https://example.com/camping-tent",
        "monthly_traffic": 3200,
        "volume": 30000,
        "difficulty": 40,
        "cpc_usd": 0.9,
        "intents": [
          "commercial"
        ],
        "updated_at": "2025-11-18T00:00:00.000Z"
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "seo.domains.keywords.list",
    "platform": "seo",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.1008",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other SEO Keywords & Backlinks endpoints

- [Top pages of a website](https://feedmcp.com/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0698
- [Organic competitors of a website](https://feedmcp.com/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0465
- [Keyword gap with a competitor](https://feedmcp.com/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0543
- [Backlinks in detail](https://feedmcp.com/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0775
- [Referring domains of a website](https://feedmcp.com/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.062
- [Anchor text of a website](https://feedmcp.com/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.062
- [Keyword volume and difficulty in bulk](https://feedmcp.com/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0698
- [Long-tail keyword suggestions](https://feedmcp.com/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0698
- [AI prompt volume](https://feedmcp.com/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0558

## Questions

### How much does the Keywords a website ranks for endpoint cost?

$0.1008 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

For a website pass its main domain, such as nike.com, not a subdomain; for keywords pass the keywords, with country to pick the country.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `seo.domains.keywords.list`.

---

HTML version: https://feedmcp.com/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/seo/domains/keywords/list/](https://feedmcp.com/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
