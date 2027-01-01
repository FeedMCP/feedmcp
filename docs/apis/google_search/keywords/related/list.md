---
title: "Google related questions and searches API: $0.003 a call | FeedMCP"
description: "The People Also Ask questions and related searches on the Google results page for a keyword, by country, language and device. Use them for FAQs, topics and long-tail keywords. $0.003 per call that returns keywords. No keywords found, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/google_search/keywords/related/list/"
---
[Data APIs](../../../../apis.md) / [Google Search](../../../google_search.md)


# Google related questions and searches API

The People Also Ask questions and related searches on the Google results page for a keyword, by country, language and device. Use them for FAQs, topics and long-tail keywords.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/google_search/keywords/related/list` |
| ID | `google_search.keywords.related.list` |
| Price | **$0.003** / call |
| Returns | A page of Trend objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `label` question marks a People Also Ask question and related marks a search from the foot of the page; each group has its own ranking. Usually 4 questions and 4 to 8 searches. Rare keywords may have none: you get an empty list, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
| `country` | `US` / `GB` / `CA` / `AU` / `NZ` / `IE` / `IN` / `SG` / `JP` / `KR` / `TW` / `HK` / `MY` / `TH` / `ID` / `PH` / `VN` / `DE` / `FR` / `ES` / `IT` / `NL` / `SE` / `PL` / `CH` / `AT` / `BE` / `PT` / `DK` / `NO` / `FI` / `TR` / `AE` / `SA` / `IL` / `ZA` / `BR` / `MX` / `AR` / `CL` / `CO` / `CZ` / `GR` / `HU` / `RO` / `UA` / `EG` / `NG` / `KE` / `PK` / `BD` / `RU` | no | Country or region to search from, a two-letter code; default `US` |
| `language` | `en` / `zh-CN` / `zh-TW` / `ja` / `ko` / `es` / `fr` / `de` / `it` / `pt` / `pt-BR` / `nl` / `pl` / `ru` / `tr` / `ar` / `id` / `th` / `vi` / `hi` | no | Search language; match it to the language of your keyword; default `en` |
| `device` | `desktop` / `mobile` | no | Results as seen on a computer (desktop) or a phone (mobile); default `desktop` |

## Returned fields

`data.items` is a list of Trend objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `rank` | number | Rank; 0 means pinned |
| `platform` | string | Platform |
| `keyword` | string | Term |
| `heat` | number \| null | Heat (each platform counts its own way) |
| `label` | string \| null | Label, such as pinned or hot |
| `url` | string \| null | Search link on the platform |

## When you are charged

$0.003 per call that returns keywords. No keywords found, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=google_search.keywords.related.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_search/keywords/related/list?keyword=best+running+shoes" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_search/keywords/related/list",
    params={"keyword": "best running shoes"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_search/keywords/related/list?keyword=best+running+shoes", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "google_search.keywords.related.list",
  "params": {
    "keyword": "best running shoes"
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
        "platform": "google_search",
        "keyword": "Which running shoes are best for beginners?",
        "heat": null,
        "label": "question",
        "url": "https://www.google.com/search?q=Which%20running%20shoes%20are%20best%20for%20beginners%3F"
      },
      {
        "rank": 2,
        "platform": "google_search",
        "keyword": "How long do running shoes last?",
        "heat": null,
        "label": "question",
        "url": "https://www.google.com/search?q=How%20long%20do%20running%20shoes%20last%3F"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "google_search.keywords.related.list",
    "platform": "google_search",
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

## Other Google Search endpoints

- [Google search results](https://feedmcp.com/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Google keyword search volume in bulk](https://feedmcp.com/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.2511

## Questions

### How much does the Google related questions and searches endpoint cost?

$0.003 per call that returns keywords. No keywords found, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

No ID needed: pass a keyword, with country and language to choose where to search.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `google_search.keywords.related.list`.

---

HTML version: https://feedmcp.com/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/google_search/keywords/related/list/](https://feedmcp.com/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
