---
title: "Keyword volume and difficulty in bulk API: $0.0698 a call | FeedMCP"
description: "Figures for up to 100 keywords in one call: monthly searches, difficulty (0–100), cost per click, ad competition, bid range, intent and the last 12 months, by country. One keyword costs the same as 100. $0.0698 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/seo/keywords/metrics/list/"
---
[Data APIs](../../../../apis.md) / [SEO Keywords & Backlinks](../../../seo.md)


# Keyword volume and difficulty in bulk API

Figures for up to 100 keywords in one call: monthly searches, difficulty (0–100), cost per click, ad competition, bid range, intent and the last 12 months, by country. One keyword costs the same as 100.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/seo/keywords/metrics/list` |
| ID | `seo.keywords.metrics.list` |
| Price | **$0.0698** / call |
| Returns | A page of Keyword objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Send your keywords together: one costs the same as 100. For a single one, `semrush.keywords.get` is cheaper. Each keyword can have up to 80 characters and 10 words. Keywords without data are left out and named in `warnings`. A lookup that finds no data is still charged.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keywords` | string | yes | Keywords, up to 100, separated by commas |
| `country` | string | no | Google figures for which country or region, a two-letter uppercase code; 94 are covered, mainland China is not; default `US` |
| `language` | string | no | Searches in which language, a two-letter lowercase code such as en or de; leave it out for the main language of the country |

## Returned fields

`data.items` is a list of Keyword objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `keyword` | string | The keyword |
| `platform` | string | Where the figures come from: ahrefs, semrush, google_search or seo |
| `country` | string \| null | Country the figures are for, a two-letter code |
| `volume` | number \| null | Searches in a month; null when there is no figure |
| `difficulty` | number \| null | Difficulty, 0–100; higher is harder to rank in the top 10 |
| `cpc_usd` | number \| null | Cost per click of a search ad, in US dollars |
| `competition_level` | string \| null | How hard advertisers compete for it: low, medium or high |
| `bid_low_usd / bid_high_usd` | number \| null | Range of bids for an ad above the results, in US dollars |
| `intents` | string[] | Search intent: informational, navigational, commercial or transactional |
| `monthly` | {month, volume}[] | Searches in each of the last 12 months, oldest first; month is YYYY-MM |
| `updated_at` | string \| null | When the figures were updated, ISO 8601 |

## When you are charged

$0.0698 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=seo.keywords.metrics.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/seo/keywords/metrics/list?keywords=running+shoes%2C+trail+shoes" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/seo/keywords/metrics/list",
    params={"keywords": "running shoes, trail shoes"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/seo/keywords/metrics/list?keywords=running+shoes%2C+trail+shoes", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "seo.keywords.metrics.list",
  "params": {
    "keywords": "running shoes, trail shoes"
  },
  "max_price": "0.0698"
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
        "platform": "seo",
        "keyword": "running shoes",
        "country": "US",
        "volume": 246000,
        "difficulty": 35,
        "cpc_usd": 1.48,
        "competition_level": "low",
        "bid_low_usd": 0.26,
        "bid_high_usd": 2.33,
        "intents": [
          "commercial"
        ],
        "monthly": [
          {
            "month": "2025-10",
            "volume": 10500
          },
          {
            "month": "2025-11",
            "volume": 11000
          }
        ],
        "updated_at": "2025-11-18T00:00:00.000Z"
      },
      {
        "platform": "seo",
        "keyword": "trail shoes",
        "country": "US",
        "volume": 196000,
        "difficulty": 35,
        "cpc_usd": 1.48,
        "competition_level": "low",
        "bid_low_usd": 0.26,
        "bid_high_usd": 2.33,
        "intents": [
          "commercial"
        ],
        "monthly": [
          {
            "month": "2025-10",
            "volume": 10500
          },
          {
            "month": "2025-11",
            "volume": 11000
          }
        ],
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
    "endpoint": "seo.keywords.metrics.list",
    "platform": "seo",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0698",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other SEO Keywords & Backlinks endpoints

- [Keywords a website ranks for](https://feedmcp.com/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.1008
- [Top pages of a website](https://feedmcp.com/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0698
- [Organic competitors of a website](https://feedmcp.com/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0465
- [Keyword gap with a competitor](https://feedmcp.com/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0543
- [Backlinks in detail](https://feedmcp.com/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0775
- [Referring domains of a website](https://feedmcp.com/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.062
- [Anchor text of a website](https://feedmcp.com/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.062
- [Long-tail keyword suggestions](https://feedmcp.com/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0698
- [AI prompt volume](https://feedmcp.com/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0558

## Questions

### How much does the Keyword volume and difficulty in bulk endpoint cost?

$0.0698 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

For a website pass its main domain, such as nike.com, not a subdomain; for keywords pass the keywords, with country to pick the country.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `seo.keywords.metrics.list`.

---

HTML version: https://feedmcp.com/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/seo/keywords/metrics/list/](https://feedmcp.com/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
