---
title: "Semrush keyword overview API: $0.0124 a call | FeedMCP"
description: "Semrush figures for one keyword: monthly searches, difficulty, cost per click, ad competition and intent, plus up to 30 related keywords and 30 questions, each with volume and difficulty, by country. $0.0124 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/semrush/keywords/get/"
---
[Data APIs](../../../apis.md) / [Semrush](../../semrush.md)


# Semrush keyword overview API

Semrush figures for one keyword: monthly searches, difficulty, cost per click, ad competition and intent, plus up to 30 related keywords and 30 questions, each with volume and difficulty, by country.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/semrush/keywords/get` |
| ID | `semrush.keywords.get` |
| Price | **$0.0124** / call |
| Returns | One Keyword object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> One keyword a call, usually 6–20 seconds, so set a 60-second timeout. For a batch use `seo.keywords.metrics.list`. A keyword it does not know returns 404, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
| `country` | string | no | Google figures for which country or region, a two-letter uppercase code; 100 are covered, mainland China is not; default `US` |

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
| `competition` | number \| null | How hard advertisers compete for it, 0–1 |
| `intents` | string[] | Search intent: informational, navigational, commercial or transactional |
| `referring_domains_median` | number \| null | Median number of websites linking to the pages that rank now |
| `related_keywords / questions` | {keyword, volume, difficulty}[] | Related keywords and questions, up to 30 each, the most searched first |

## When you are charged

$0.0124 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=semrush.keywords.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/semrush/keywords/get?keyword=running+shoes" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/semrush/keywords/get",
    params={"keyword": "running shoes"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/semrush/keywords/get?keyword=running+shoes", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "semrush.keywords.get",
  "params": {
    "keyword": "running shoes"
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
      "platform": "semrush",
      "keyword": "running shoes",
      "country": "US",
      "volume": 246000,
      "difficulty": 45,
      "cpc_usd": 0.5,
      "competition": 1,
      "intents": [
        "commercial"
      ],
      "referring_domains_median": 8,
      "related_keywords": [
        {
          "keyword": "trail running shoes",
          "volume": 135000,
          "difficulty": 43
        }
      ],
      "questions": [
        {
          "keyword": "what are the best running shoes",
          "volume": 3600,
          "difficulty": 26
        }
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "semrush.keywords.get",
    "platform": "semrush",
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

## Other Semrush endpoints

- [Semrush website overview](https://feedmcp.com/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0124

## Questions

### How much does the Semrush keyword overview endpoint cost?

$0.0124 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

For a website pass its main domain, such as nike.com; for a keyword pass the keyword, with country to pick the country.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `semrush.keywords.get`.

---

HTML version: https://feedmcp.com/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/semrush/keywords/get/](https://feedmcp.com/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
