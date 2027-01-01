---
title: "Google Trends interest by region API: $0.003 a call | FeedMCP"
description: "Which countries search for a keyword most, or which states and provinces once you pick a country; pass up to five keywords to see which one each place searches more. From the past day to five years. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/google_trends/keywords/regions/list/"
---
[Data APIs](../../../../apis.md) / [Google Trends](../../../google_trends.md)


# Google Trends interest by region API

Which countries search for a keyword most, or which states and provinces once you pick a country; pass up to five keywords to see which one each place searches more. From the past day to five years.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/google_trends/keywords/regions/list` |
| ID | `google_trends.keywords.regions.list` |
| Price | **$0.003** / call |
| Returns | A page of Breakdown objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> One group per keyword, with the places in `items`. For a single keyword read `value`: 0–100, where the place that searches most is 100; it is relative interest, not a count. For several keywords read `share`: how the searches in one place split between them. Usually 5–20 seconds, so set a 60-second timeout. Too few searches give an empty list, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keywords` | string | yes | Keywords, up to five, separated by commas |
| `country` | `US` / `GB` / `CA` / `AU` / `NZ` / `IE` / `IN` / `SG` / `JP` / `KR` / `TW` / `CN` / `MY` / `TH` / `ID` / `PH` / `VN` / `DE` / `FR` / `ES` / `IT` / `NL` / `SE` / `PL` / `CH` / `AT` / `BE` / `PT` / `DK` / `NO` / `FI` / `TR` / `AE` / `SA` / `IL` / `ZA` / `BR` / `MX` / `AR` / `CL` / `CO` / `PE` / `VE` / `CZ` / `GR` / `HU` / `RO` / `BG` / `RS` / `SK` / `UA` / `RU` / `KZ` / `EG` / `NG` / `KE` / `MA` / `DZ` / `PK` / `BD` / `LK` | no | Only this country or region, a two-letter code; leave it out for the whole world |
| `time` | `day` / `week` / `month` / `quarter` / `year` / `five_years` | no | How far back: day, week, month, quarter, year or five_years; default `year` |
| `type` | `web` / `images` / `news` / `youtube` / `shopping` | no | Which search: web, images, news, youtube or shopping; default `web` |

## Returned fields

`data.items` is a list of Breakdown objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `platform` | string | Platform |
| `dimension` | string | Dimension: gender, age, search_traffic, interest, topic or site for website audiences; region for Google interest by region |
| `title` | string \| null | The platform's name for it, such as 年龄分布 |
| `summary` | string \| null | The one-line summary the platform gives |
| `items` | {label, value, share, tgi}[] | Count, share (0–1) and TGI (100 is average, above means stronger preference; Ocean Engine only) per item, largest first |

## When you are charged

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=google_trends.keywords.regions.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_trends/keywords/regions/list?keywords=labubu" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_trends/keywords/regions/list",
    params={"keywords": "labubu"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_trends/keywords/regions/list?keywords=labubu", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "google_trends.keywords.regions.list",
  "params": {
    "keywords": "labubu"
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
        "platform": "google_trends",
        "dimension": "region",
        "title": "labubu",
        "summary": null,
        "items": [
          {
            "label": "Thailand",
            "value": 100,
            "share": null
          },
          {
            "label": "Singapore",
            "value": 66,
            "share": null
          },
          {
            "label": "United States",
            "value": 20,
            "share": null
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
    "endpoint": "google_trends.keywords.regions.list",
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
- [Google Trends related queries](https://feedmcp.com/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Google Trends interest by region endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

No ID needed: pass a keyword, with country to pick the country.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `google_trends.keywords.regions.list`.

---

HTML version: https://feedmcp.com/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/google_trends/keywords/regions/list/](https://feedmcp.com/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
