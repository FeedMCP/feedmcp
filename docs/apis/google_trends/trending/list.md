---
title: "Google trending searches API: $0.003 a call | FeedMCP"
description: "The 10 searches rising on Google right now in a country or region: approximate volume, when it started and the related news with links, in 52 countries and regions. $0.003 per call that returns the list. An empty list (the platform did not answer), platform errors and timeouts are free; just retry."
canonical: "https://feedmcp.com/apis/google_trends/trending/list/"
---
[Data APIs](../../../apis.md) / [Google Trends](../../google_trends.md)


# Google trending searches API

The 10 searches rising on Google right now in a country or region: approximate volume, when it started and the related news with links, in 52 countries and regions.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/google_trends/trending/list` |
| ID | `google_trends.trending.list` |
| Price | **$0.003** / call |
| Returns | A page of Trend objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Always 10 items, with no further pages. `heat` is the approximate volume Google gives and `label` its wording, such as 2000+. The list keeps changing, so call it on a schedule to collect more.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `country` | `US` / `GB` / `CA` / `AU` / `NZ` / `IE` / `IN` / `SG` / `JP` / `KR` / `TW` / `HK` / `MY` / `TH` / `ID` / `PH` / `VN` / `DE` / `FR` / `ES` / `IT` / `NL` / `SE` / `PL` / `CH` / `AT` / `BE` / `PT` / `DK` / `NO` / `FI` / `TR` / `AE` / `SA` / `IL` / `ZA` / `BR` / `MX` / `AR` / `CL` / `CO` / `CZ` / `GR` / `HU` / `RO` / `UA` / `EG` / `NG` / `KE` / `PK` / `BD` / `RU` | no | Country or region, a two-letter code; default `US` |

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
| `started_at` | string \| null | When it started trending, ISO 8601, UTC |
| `news` | object[] | Related news: title, url and source |

## When you are charged

$0.003 per call that returns the list. An empty list (the platform did not answer), platform errors and timeouts are free; just retry.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=google_trends.trending.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_trends/trending/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_trends/trending/list",
    params={},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_trends/trending/list", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "google_trends.trending.list",
  "params": {},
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
        "platform": "google_trends",
        "keyword": "example team score",
        "heat": 2000,
        "label": "2000+",
        "url": "https://www.google.com/search?q=example%20team%20score",
        "started_at": "2025-11-19T04:50:00.000Z",
        "news": [
          {
            "title": "News about example team score",
            "url": "https://example.com/news",
            "source": "Example News"
          }
        ]
      },
      {
        "rank": 2,
        "platform": "google_trends",
        "keyword": "example movie",
        "heat": 500,
        "label": "500+",
        "url": "https://www.google.com/search?q=example%20movie",
        "started_at": "2025-11-19T04:50:00.000Z",
        "news": [
          {
            "title": "News about example movie",
            "url": "https://example.com/news",
            "source": "Example News"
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
    "endpoint": "google_trends.trending.list",
    "platform": "google_trends",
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

## Other Google Trends endpoints

- [Google Trends interest over time](https://feedmcp.com/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0062
- [Google Trends comparison](https://feedmcp.com/apis/google_trends/keywords/compare/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0062
- [Google autocomplete suggestions](https://feedmcp.com/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Google Trends interest by region](https://feedmcp.com/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Google Trends related queries](https://feedmcp.com/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Google trending searches endpoint cost?

$0.003 per call that returns the list. An empty list (the platform did not answer), platform errors and timeouts are free; just retry.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

No ID needed: pass a keyword, with country to pick the country.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `google_trends.trending.list`.

---

HTML version: https://feedmcp.com/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/google_trends/trending/list/](https://feedmcp.com/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
