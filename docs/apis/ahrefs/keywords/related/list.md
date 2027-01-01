---
title: "Ahrefs keyword ideas API: $0.0086 a call | FeedMCP"
description: "Up to 20 related keywords and 20 questions from Ahrefs for a seed keyword, each with a search volume range and a difficulty band. $0.0086 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/ahrefs/keywords/related/list/"
---
[Data APIs](../../../../apis.md) / [Ahrefs](../../../ahrefs.md)


# Ahrefs keyword ideas API

Up to 20 related keywords and 20 questions from Ahrefs for a seed keyword, each with a search volume range and a difficulty band.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/ahrefs/keywords/related/list` |
| ID | `ahrefs.keywords.related.list` |
| Price | **$0.0086** / call |
| Returns | A page of Keyword objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Volume comes as a range and difficulty as a band, and many keywords have no band. For exact figures pass the ones you pick to `seo.keywords.metrics.list`, up to 100 at a time. No further pages. A lookup that finds no data is still charged.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
| `country` | string | no | Google figures for which country or region, a two-letter uppercase code; 94 are covered, mainland China is not; default `US` |

## Returned fields

`data.items` is a list of Keyword objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `keyword` | string | The keyword |
| `platform` | string | Where the figures come from: ahrefs, semrush, google_search or seo |
| `country` | string \| null | Country the figures are for, a two-letter code |
| `type` | string | idea or question |
| `volume` | number \| null | Searches in a month; null when there is no figure |
| `volume_range` | string \| null | Monthly searches as a range, such as 1000+, 10000+ or <100 |
| `difficulty_level` | string \| null | Difficulty band: easy, medium, hard or super_hard; null without data |
| `updated_at` | string \| null | When the figures were updated, ISO 8601 |

## When you are charged

$0.0086 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=ahrefs.keywords.related.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/ahrefs/keywords/related/list?keyword=running+shoes" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/ahrefs/keywords/related/list",
    params={"keyword": "running shoes"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/ahrefs/keywords/related/list?keyword=running+shoes", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "ahrefs.keywords.related.list",
  "params": {
    "keyword": "running shoes"
  },
  "max_price": "0.0086"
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
        "platform": "ahrefs",
        "keyword": "running shoes for women",
        "country": "US",
        "type": "idea",
        "volume": null,
        "volume_range": "10000+",
        "difficulty_level": "medium",
        "updated_at": "2025-11-18T00:00:00.000Z"
      },
      {
        "platform": "ahrefs",
        "keyword": "how to choose running shoes",
        "country": "US",
        "type": "question",
        "volume": null,
        "volume_range": "1000+",
        "difficulty_level": "easy",
        "updated_at": "2025-11-18T00:00:00.000Z"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "ahrefs.keywords.related.list",
    "platform": "ahrefs",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0086",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Ahrefs endpoints

- [Ahrefs website overview](https://feedmcp.com/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0116
- [Ahrefs backlinks](https://feedmcp.com/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0233
- [Ahrefs keyword difficulty](https://feedmcp.com/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0124

## Questions

### How much does the Ahrefs keyword ideas endpoint cost?

$0.0086 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

For a website pass its domain, such as nike.com; for a keyword pass the keyword, with country to pick the country.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `ahrefs.keywords.related.list`.

---

HTML version: https://feedmcp.com/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/ahrefs/keywords/related/list/](https://feedmcp.com/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
