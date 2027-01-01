---
title: "Google search results API: $0.003 a call | FeedMCP"
description: "Organic Google results for a keyword: position, title, address, snippet, site name and date, by country, language, device and time range. 10 to 30 in one call and up to position 100 page by page. Use it to check rankings and watch competitors. $0.003 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/google_search/results/search/"
---
[Data APIs](../../../apis.md) / [Google Search](../../google_search.md)


# Google search results API

Organic Google results for a keyword: position, title, address, snippet, site name and date, by country, language, device and time range. 10 to 30 in one call and up to position 100 page by page. Use it to check rankings and watch competitors.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/google_search/results/search` |
| ID | `google_search.results.search` |
| Price | **$0.003** / call |
| Returns | A page of Search result objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Organic results only: no ads, maps or AI Overviews. A Google page sometimes has fewer than 10 results, so go by `position`. For the top 30, set `pages` to 3 and get them in one call at the same price; further pages have about 10 each. Usually 3–10 seconds; set a 60-second timeout. To find where a website ranks, look for its domain in the results, and go on to the next page if it is not in the top 30.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
| `country` | `US` / `GB` / `CA` / `AU` / `NZ` / `IE` / `IN` / `SG` / `JP` / `KR` / `TW` / `HK` / `MY` / `TH` / `ID` / `PH` / `VN` / `DE` / `FR` / `ES` / `IT` / `NL` / `SE` / `PL` / `CH` / `AT` / `BE` / `PT` / `DK` / `NO` / `FI` / `TR` / `AE` / `SA` / `IL` / `ZA` / `BR` / `MX` / `AR` / `CL` / `CO` / `CZ` / `GR` / `HU` / `RO` / `UA` / `EG` / `NG` / `KE` / `PK` / `BD` / `RU` | no | Country or region to search from, a two-letter code; default `US` |
| `language` | `en` / `zh-CN` / `zh-TW` / `ja` / `ko` / `es` / `fr` / `de` / `it` / `pt` / `pt-BR` / `nl` / `pl` / `ru` / `tr` / `ar` / `id` / `th` / `vi` / `hi` | no | Search language; match it to the language of your keyword; default `en` |
| `device` | `desktop` / `mobile` | no | Results as seen on a computer (desktop) or a phone (mobile); default `desktop` |
| `pages` | integer | no | How many pages to fetch in the first call, about 10 results each, up to 3, at the same price; default `1` |
| `time` | `any` / `day` / `week` / `month` / `year` | no | Only pages from the past day, week, month or year; any for no limit; default `any` |
| `cursor` | string | no | Pagination cursor. Leave it out for the first page; pass page.next_cursor for the next. Each page is billed on its own |

## Returned fields

`data.items` is a list of Search result objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `position` | number | Organic position, counted on across pages |
| `url` | string | Link to the page |
| `title` | string \| null | Title |
| `snippet` | string \| null | Snippet |
| `site` | string \| null | Name of the site |
| `date` | string \| null | Date as Google shows it, such as Dec 8, 2026 or 4 weeks ago |
| `platform` | string | Always google_search |

## When you are charged

$0.003 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=google_search.results.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_search/results/search?keyword=best+running+shoes" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_search/results/search",
    params={"keyword": "best running shoes"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_search/results/search?keyword=best+running+shoes", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "google_search.results.search",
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
        "platform": "google_search",
        "position": 1,
        "url": "https://www.example.com/best-running-shoes",
        "title": "Best running shoes, tested (example.com)",
        "snippet": "We compared 30 pairs on roads and trails.",
        "site": "example.com",
        "date": "Nov 18, 2025"
      },
      {
        "platform": "google_search",
        "position": 2,
        "url": "https://www.example.org/best-running-shoes",
        "title": "Best running shoes, tested (example.org)",
        "snippet": "We compared 30 pairs on roads and trails.",
        "site": "example.org",
        "date": null
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "google_search.results.search",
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

- [Google related questions and searches](https://feedmcp.com/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Google keyword search volume in bulk](https://feedmcp.com/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.2511

## Questions

### How much does the Google search results endpoint cost?

$0.003 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

No ID needed: pass a keyword, with country and language to choose where to search.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `google_search.results.search`.

---

HTML version: https://feedmcp.com/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/google_search/results/search/](https://feedmcp.com/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
