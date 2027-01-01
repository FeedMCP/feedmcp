---
title: "Keyword gap with a competitor API: $0.0543 a call | FeedMCP"
description: "Compare your website with a competitor: keywords they rank for and you do not, or keywords you both rank for, up to 100, those that bring them the most traffic first, with search volume, difficulty, cost per click, intent and both positions. $0.0543 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/seo/domains/keyword_gap/list/"
---
[Data APIs](../../../../apis.md) / [SEO Keywords & Backlinks](../../../seo.md)


# Keyword gap with a competitor API

Compare your website with a competitor: keywords they rank for and you do not, or keywords you both rank for, up to 100, those that bring them the most traffic first, with search volume, difficulty, cost per click, intent and both positions.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/seo/domains/keyword_gap/list` |
| ID | `seo.domains.keyword_gap.list` |
| Price | **$0.0543** / call |
| Returns | A page of Keyword objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `position` and `url` are your website; `competitor_position` and `competitor_url` are the competitor. With `type` competitor_only your side is null. Brand names of the competitor are in the list too; take them out before you pick. No data gives an empty list, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `domain` | string | yes | Your website, by its main domain, such as nike.com |
| `competitor` | string | yes | The competitor, by its main domain, such as adidas.com |
| `type` | `competitor_only` / `shared` | no | competitor_only for keywords they rank for and you do not, shared for keywords you both rank for; default `competitor_only` |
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
| `intents` | string[] | Search intent: informational, navigational, commercial or transactional |
| `position` | number \| null | Organic position of the website you asked about; null when it does not rank |
| `url` | string \| null | The page that ranks |
| `competitor_position / competitor_url / competitor_traffic` | number \| string \| null | Position and ranking page of the competitor, and the visits the keyword brings it each month |

## When you are charged

$0.0543 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=seo.domains.keyword_gap.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/seo/domains/keyword_gap/list?domain=nike.com&competitor=adidas.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/seo/domains/keyword_gap/list",
    params={"domain": "nike.com","competitor": "adidas.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/seo/domains/keyword_gap/list?domain=nike.com&competitor=adidas.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "seo.domains.keyword_gap.list",
  "params": {
    "domain": "nike.com",
    "competitor": "adidas.com"
  },
  "max_price": "0.0543"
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
        "keyword": "ultralight tent",
        "country": "US",
        "volume": 22000,
        "difficulty": 30,
        "cpc_usd": 0.8,
        "competition_level": "high",
        "intents": [
          "commercial"
        ],
        "position": null,
        "url": null,
        "competitor_position": 1,
        "competitor_url": "https://example.org/ultralight-tent",
        "competitor_traffic": 3100
      },
      {
        "platform": "seo",
        "keyword": "hiking poles",
        "country": "US",
        "volume": 18000,
        "difficulty": 30,
        "cpc_usd": 0.8,
        "competition_level": "high",
        "intents": [
          "commercial"
        ],
        "position": null,
        "url": null,
        "competitor_position": 2,
        "competitor_url": "https://example.org/hiking-poles",
        "competitor_traffic": 3100
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "seo.domains.keyword_gap.list",
    "platform": "seo",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0543",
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
- [Backlinks in detail](https://feedmcp.com/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0775
- [Referring domains of a website](https://feedmcp.com/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.062
- [Anchor text of a website](https://feedmcp.com/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.062
- [Keyword volume and difficulty in bulk](https://feedmcp.com/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0698
- [Long-tail keyword suggestions](https://feedmcp.com/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0698
- [AI prompt volume](https://feedmcp.com/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0558

## Questions

### How much does the Keyword gap with a competitor endpoint cost?

$0.0543 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

For a website pass its main domain, such as nike.com, not a subdomain; for keywords pass the keywords, with country to pick the country.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `seo.domains.keyword_gap.list`.

---

HTML version: https://feedmcp.com/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/seo/domains/keyword_gap/list/](https://feedmcp.com/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
