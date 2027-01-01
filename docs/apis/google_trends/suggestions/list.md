---
title: "Google autocomplete suggestions API: $0.003 a call | FeedMCP"
description: "What Google suggests in the search box as you type a keyword, up to 10, for web, images, news, YouTube or shopping search, by country and language. Use it to find long-tail keywords. $0.003 per call that returns keywords. No keywords found, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/google_trends/suggestions/list/"
---
[Data APIs](../../../apis.md) / [Google Trends](../../google_trends.md)


# Google autocomplete suggestions API

What Google suggests in the search box as you type a keyword, up to 10, for web, images, news, YouTube or shopping search, by country and language. Use it to find long-tail keywords.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/google_trends/suggestions/list` |
| ID | `google_trends.suggestions.list` |
| Price | **$0.003** / call |
| Returns | A page of Trend objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> In the order Google shows them. Google does not publish volumes, so `heat` is null. Rare keywords have no suggestions: you get an empty list, free of charge. To dig deeper, add a letter or a word after the keyword and call again.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
| `country` | `US` / `GB` / `CA` / `AU` / `NZ` / `IE` / `IN` / `SG` / `JP` / `KR` / `TW` / `HK` / `MY` / `TH` / `ID` / `PH` / `VN` / `DE` / `FR` / `ES` / `IT` / `NL` / `SE` / `PL` / `CH` / `AT` / `BE` / `PT` / `DK` / `NO` / `FI` / `TR` / `AE` / `SA` / `IL` / `ZA` / `BR` / `MX` / `AR` / `CL` / `CO` / `CZ` / `GR` / `HU` / `RO` / `UA` / `EG` / `NG` / `KE` / `PK` / `BD` / `RU` | no | Country or region to search from, a two-letter code; default `US` |
| `language` | `en` / `zh-CN` / `zh-TW` / `ja` / `ko` / `es` / `fr` / `de` / `it` / `pt` / `pt-BR` / `nl` / `pl` / `ru` / `tr` / `ar` / `id` / `th` / `vi` / `hi` | no | Language; match it to the language of your keyword; default `en` |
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

## When you are charged

$0.003 per call that returns keywords. No keywords found, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=google_trends.suggestions.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_trends/suggestions/list?keyword=best+wireless+earbuds+for" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_trends/suggestions/list",
    params={"keyword": "best wireless earbuds for"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_trends/suggestions/list?keyword=best+wireless+earbuds+for", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "google_trends.suggestions.list",
  "params": {
    "keyword": "best wireless earbuds for"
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
        "keyword": "best wireless earbuds for running",
        "heat": null,
        "label": null,
        "url": "https://www.google.com/search?q=best%20wireless%20earbuds%20for%20running"
      },
      {
        "rank": 2,
        "platform": "google_trends",
        "keyword": "best wireless earbuds for small ears",
        "heat": null,
        "label": null,
        "url": "https://www.google.com/search?q=best%20wireless%20earbuds%20for%20small%20ears"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "google_trends.suggestions.list",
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
- [Google trending searches](https://feedmcp.com/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Google Trends interest by region](https://feedmcp.com/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Google Trends related queries](https://feedmcp.com/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Google autocomplete suggestions endpoint cost?

$0.003 per call that returns keywords. No keywords found, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

No ID needed: pass a keyword, with country to pick the country.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `google_trends.suggestions.list`.

---

HTML version: https://feedmcp.com/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/google_trends/suggestions/list/](https://feedmcp.com/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
