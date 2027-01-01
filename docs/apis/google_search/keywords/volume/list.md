---
title: "Google keyword search volume in bulk API: $0.2511 a call | FeedMCP"
description: "US monthly Google search volume for up to 1,000 keywords in one call, with the last 12 months. One price per call, so more keywords cost less each; for up to 100, seo.keywords.metrics.list is cheaper and adds difficulty and bids. $0.2511 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/google_search/keywords/volume/list/"
---
[Data APIs](../../../../apis.md) / [Google Search](../../../google_search.md)


# Google keyword search volume in bulk API

US monthly Google search volume for up to 1,000 keywords in one call, with the last 12 months. One price per call, so more keywords cost less each; for up to 100, seo.keywords.metrics.list is cheaper and adds difficulty and bids.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/google_search/keywords/volume/list` |
| ID | `google_search.keywords.volume.list` |
| Price | **$0.2511** / call |
| Returns | A page of Keyword objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> US figures only. One price per call, however many keywords you pass; for up to 100, for other countries, or for difficulty and bids, use `seo.keywords.metrics.list`. Keywords without data are left out and named in `warnings`. Over HTTP the parameters travel in the address, so split very long lists. A lookup that finds no data is still charged.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keywords` | string | yes | Keywords, up to 1,000, separated by commas |

## Returned fields

`data.items` is a list of Keyword objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `keyword` | string | The keyword |
| `platform` | string | Where the figures come from: ahrefs, semrush, google_search or seo |
| `country` | string \| null | Country the figures are for, a two-letter code |
| `volume` | number \| null | Searches in a month; null when there is no figure |
| `monthly` | {month, volume}[] | Searches in each of the last 12 months, oldest first; month is YYYY-MM |

## When you are charged

$0.2511 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=google_search.keywords.volume.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_search/keywords/volume/list?keywords=running+shoes%2C+trail+shoes" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_search/keywords/volume/list",
    params={"keywords": "running shoes, trail shoes"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_search/keywords/volume/list?keywords=running+shoes%2C+trail+shoes", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "google_search.keywords.volume.list",
  "params": {
    "keywords": "running shoes, trail shoes"
  },
  "max_price": "0.2511"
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
        "platform": "google_search",
        "keyword": "running shoes",
        "country": "US",
        "volume": 11000,
        "monthly": [
          {
            "month": "2025-10",
            "volume": 10500
          },
          {
            "month": "2025-11",
            "volume": 11000
          }
        ]
      },
      {
        "platform": "google_search",
        "keyword": "trail shoes",
        "country": "US",
        "volume": 10000,
        "monthly": [
          {
            "month": "2025-10",
            "volume": 10500
          },
          {
            "month": "2025-11",
            "volume": 11000
          }
        ]
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "google_search.keywords.volume.list",
    "platform": "google_search",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.2511",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Google Search endpoints

- [Google search results](https://feedmcp.com/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Google related questions and searches](https://feedmcp.com/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Google keyword search volume in bulk endpoint cost?

$0.2511 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

No ID needed: pass a keyword, with country and language to choose where to search.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `google_search.keywords.volume.list`.

---

HTML version: https://feedmcp.com/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/google_search/keywords/volume/list/](https://feedmcp.com/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
