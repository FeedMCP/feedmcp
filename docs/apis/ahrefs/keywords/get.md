---
title: "Ahrefs keyword difficulty API: $0.0124 a call | FeedMCP"
description: "Ahrefs figures for one keyword: Keyword Difficulty (KD, 0–100), monthly searches, cost per click and about how many referring domains it takes to reach the top 10. $0.0124 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/ahrefs/keywords/get/"
---
[Data APIs](../../../apis.md) / [Ahrefs](../../ahrefs.md)


# Ahrefs keyword difficulty API

Ahrefs figures for one keyword: Keyword Difficulty (KD, 0–100), monthly searches, cost per click and about how many referring domains it takes to reach the top 10.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/ahrefs/keywords/get` |
| ID | `ahrefs.keywords.get` |
| Price | **$0.0124** / call |
| Returns | One Keyword object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Usually 10–30 seconds, so set a 60-second timeout. For some keywords Ahrefs gives a difficulty but no volume, which is then null. For volume alone, `semrush.keywords.get` is quicker. A lookup that finds no data is still charged.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
| `country` | string | no | Google figures for which country or region, a two-letter uppercase code; 94 are covered, mainland China is not; default `US` |

## Returned fields

`data.item` is one Keyword object, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `keyword` | string | The keyword |
| `platform` | string | Where the figures come from: ahrefs, semrush, google_search or seo |
| `country` | string \| null | Country the figures are for, a two-letter code |
| `volume` | number \| null | Searches in a month; null when there is no figure |
| `difficulty` | number \| null | Difficulty, 0–100; higher is harder to rank in the top 10 |
| `cpc_usd` | number \| null | Cost per click of a search ad, in US dollars |
| `referring_domains_needed` | number \| null | About how many websites must link to a page for it to reach the top 10 |
| `updated_at` | string \| null | When the figures were updated, ISO 8601 |

## When you are charged

$0.0124 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=ahrefs.keywords.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/ahrefs/keywords/get?keyword=kaffeemaschine" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/ahrefs/keywords/get",
    params={"keyword": "kaffeemaschine"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/ahrefs/keywords/get?keyword=kaffeemaschine", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "ahrefs.keywords.get",
  "params": {
    "keyword": "kaffeemaschine"
  },
  "max_price": "0.0124"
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
      "platform": "ahrefs",
      "keyword": "kaffeemaschine",
      "country": "US",
      "volume": 54000,
      "difficulty": 28,
      "cpc_usd": 0.45,
      "referring_domains_needed": 33,
      "updated_at": "2025-11-18T00:00:00.000Z"
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "ahrefs.keywords.get",
    "platform": "ahrefs",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0124",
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
- [Ahrefs keyword ideas](https://feedmcp.com/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0086

## Questions

### How much does the Ahrefs keyword difficulty endpoint cost?

$0.0124 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

For a website pass its domain, such as nike.com; for a keyword pass the keyword, with country to pick the country.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `ahrefs.keywords.get`.

---

HTML version: https://feedmcp.com/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/ahrefs/keywords/get/](https://feedmcp.com/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
