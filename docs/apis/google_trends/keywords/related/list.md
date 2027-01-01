---
title: "Google Trends related queries API: $0.003 a call | FeedMCP"
description: "What people who search for a keyword also search for: up to 25 top queries with relative interest and up to 25 rising ones with their growth, by country, period and search type. Use it to find new keywords and topics. $0.003 per call that returns keywords. No keywords found, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/google_trends/keywords/related/list/"
---
[Data APIs](../../../../apis.md) / [Google Trends](../../../google_trends.md)


# Google Trends related queries API

What people who search for a keyword also search for: up to 25 top queries with relative interest and up to 25 rising ones with their growth, by country, period and search type. Use it to find new keywords and topics.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/google_trends/keywords/related/list` |
| ID | `google_trends.keywords.related.list` |
| Price | **$0.003** / call |
| Returns | A page of Trend objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `label` top marks the most searched, with relative interest from 0 to 100 in `heat`; rising marks the fastest growing, with the growth in `growth_pct`. Each group has its own ranking. Usually 5–20 seconds, so set a 60-second timeout. Rare keywords have no data: you get an empty list, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
| `country` | `US` / `GB` / `CA` / `AU` / `NZ` / `IE` / `IN` / `SG` / `JP` / `KR` / `TW` / `CN` / `MY` / `TH` / `ID` / `PH` / `VN` / `DE` / `FR` / `ES` / `IT` / `NL` / `SE` / `PL` / `CH` / `AT` / `BE` / `PT` / `DK` / `NO` / `FI` / `TR` / `AE` / `SA` / `IL` / `ZA` / `BR` / `MX` / `AR` / `CL` / `CO` / `PE` / `VE` / `CZ` / `GR` / `HU` / `RO` / `BG` / `RS` / `SK` / `UA` / `RU` / `KZ` / `EG` / `NG` / `KE` / `MA` / `DZ` / `PK` / `BD` / `LK` | no | Only this country or region, a two-letter code; leave it out for the whole world |
| `time` | `day` / `week` / `month` / `quarter` / `year` / `five_years` | no | How far back: day, week, month, quarter, year or five_years; default `year` |
| `type` | `web` / `images` / `news` / `youtube` / `shopping` | no | Which search: web, images, news, youtube or shopping; default `web` |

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
| `growth_pct` | number \| null | Growth over the previous period of the same length, in percent (only when label is rising) |
| `breakout` | boolean | True for the sharpest rises, which Google calls Breakout |

## When you are charged

$0.003 per call that returns keywords. No keywords found, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=google_trends.keywords.related.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_trends/keywords/related/list?keyword=labubu" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_trends/keywords/related/list",
    params={"keyword": "labubu"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_trends/keywords/related/list?keyword=labubu", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "google_trends.keywords.related.list",
  "params": {
    "keyword": "labubu"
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
        "platform": "google_trends",
        "keyword": "labubu price",
        "heat": 100,
        "label": "top",
        "growth_pct": null,
        "breakout": false,
        "url": "https://www.google.com/search?q=labubu%20price"
      },
      {
        "rank": 2,
        "platform": "google_trends",
        "keyword": "labubu store",
        "heat": 45,
        "label": "top",
        "growth_pct": null,
        "breakout": false,
        "url": "https://www.google.com/search?q=labubu%20store"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "google_trends.keywords.related.list",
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
- [Google trending searches](https://feedmcp.com/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Google Trends interest by region](https://feedmcp.com/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Google Trends related queries endpoint cost?

$0.003 per call that returns keywords. No keywords found, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

No ID needed: pass a keyword, with country to pick the country.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `google_trends.keywords.related.list`.

---

HTML version: https://feedmcp.com/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/google_trends/keywords/related/list/](https://feedmcp.com/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
