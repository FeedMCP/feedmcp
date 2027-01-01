---
title: "Google Trends comparison API: $0.0062 a call | FeedMCP"
description: "Compare search interest in 2 to 5 keywords on one scale: a series for each, where 100 is the highest point of any of them, from the past hour back to 2004, by country. $0.0062 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/google_trends/keywords/compare/list/"
---
[Data APIs](../../../../apis.md) / [Google Trends](../../../google_trends.md)


# Google Trends comparison API

Compare search interest in 2 to 5 keywords on one scale: a series for each, where 100 is the highest point of any of them, from the past hour back to 2004, by country.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/google_trends/keywords/compare/list` |
| ID | `google_trends.keywords.compare.list` |
| Price | **$0.0062** / call |
| Returns | A page of Interest over time objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> One item per keyword, in the order you passed. All share one scale where the highest point is 100, so a keyword searched far less can be all zeros; compare keywords of similar popularity. Points are spaced as in `google_trends.keywords.history.get`. A lookup that finds no data is still charged.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keywords` | string | yes | The 2 to 5 keywords to compare, separated by commas |
| `country` | string | no | Country or region, a two-letter uppercase code; mainland China is not covered; default `US` |
| `time` | `hour` / `four_hours` / `day` / `week` / `month` / `quarter` / `year` / `five_years` / `all` | no | How far back: hour, four_hours, day, week, month, quarter, year, five_years, or all for 2004 to now; default `year` |

## Returned fields

`data.items` is a list of Interest over time objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `keyword` | string | The keyword |
| `platform` | string | Always google_trends |
| `country` | string | Country or region |
| `time` | string | How far back, the same as the time you passed |
| `points` | {date, value}[] | The series, oldest first. value runs from 0 to 100, where 100 is the highest point of the period; when comparing, the highest of all the keywords |

## When you are charged

$0.0062 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=google_trends.keywords.compare.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_trends/keywords/compare/list?keywords=nike%2C+adidas%2C+hoka" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_trends/keywords/compare/list",
    params={"keywords": "nike, adidas, hoka"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_trends/keywords/compare/list?keywords=nike%2C+adidas%2C+hoka", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "google_trends.keywords.compare.list",
  "params": {
    "keywords": "nike, adidas, hoka"
  },
  "max_price": "0.0062"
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
        "keyword": "nike",
        "country": "US",
        "time": "year",
        "points": [
          {
            "date": "2025-11-02",
            "value": 40
          },
          {
            "date": "2025-11-09",
            "value": 55
          },
          {
            "date": "2025-11-16",
            "value": 100
          }
        ]
      },
      {
        "platform": "google_trends",
        "keyword": "adidas",
        "country": "US",
        "time": "year",
        "points": [
          {
            "date": "2025-11-02",
            "value": 40
          },
          {
            "date": "2025-11-09",
            "value": 55
          },
          {
            "date": "2025-11-16",
            "value": 80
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
    "endpoint": "google_trends.keywords.compare.list",
    "platform": "google_trends",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0062",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Google Trends endpoints

- [Google Trends interest over time](https://feedmcp.com/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0062
- [Google autocomplete suggestions](https://feedmcp.com/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Google trending searches](https://feedmcp.com/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Google Trends interest by region](https://feedmcp.com/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Google Trends related queries](https://feedmcp.com/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Google Trends comparison endpoint cost?

$0.0062 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

No ID needed: pass a keyword, with country to pick the country.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `google_trends.keywords.compare.list`.

---

HTML version: https://feedmcp.com/apis/google_trends/keywords/compare/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/google_trends/keywords/compare/list/](https://feedmcp.com/apis/google_trends/keywords/compare/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
