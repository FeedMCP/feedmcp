---
title: "Semrush website overview API: $0.0124 a call | FeedMCP"
description: "Semrush figures for a website: Authority Score, monthly organic traffic and ranking keywords, traffic value, paid traffic, backlinks, referring domains, AI visibility and the 10 keywords that bring the most traffic, by country. $0.0124 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/semrush/domains/get/"
---
[Data APIs](../../../apis.md) / [Semrush](../../semrush.md)


# Semrush website overview API

Semrush figures for a website: Authority Score, monthly organic traffic and ranking keywords, traffic value, paid traffic, backlinks, referring domains, AI visibility and the 10 keywords that bring the most traffic, by country.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/semrush/domains/get` |
| ID | `semrush.domains.get` |
| Price | **$0.0124** / call |
| Returns | One Website object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Traffic and keywords are for the one country in `country`; backlinks and Authority Score are worldwide. Figures are estimates and will not match Ahrefs or Similarweb. Usually 6–20 seconds, so set a 60-second timeout. A lookup that finds no data is still charged.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `domain` | string | yes | Main domain of a website, such as nike.com, or a link from it; not a subdomain |
| `country` | string | no | Google figures for which country or region, a two-letter uppercase code; 100 are covered, mainland China is not; default `US` |

## Returned fields

`data.item` is one Website object, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Domain; pass it to the other website endpoints |
| `platform` | string | Where the figures come from: similarweb, ahrefs, semrush or seo |
| `url` | string | Link to the site |
| `country` | string \| null | Country the traffic and ranking figures are for |
| `metrics.authority_score` | number \| null | Semrush Authority Score, 0–100 |
| `metrics.monthly_traffic` | number \| null | Monthly organic search traffic (estimate) |
| `metrics.keywords` | number \| null | Keywords it ranks for on Google |
| `metrics.traffic_value_usd` | number \| null | What that organic traffic would cost in ads each month, in US dollars |
| `metrics.paid_traffic / paid_keywords / paid_traffic_cost_usd` | number \| null | Monthly search ad traffic, keywords bought and estimated spend in US dollars |
| `metrics.backlinks` | number \| null | Backlinks |
| `metrics.dofollow_backlinks / nofollow_backlinks` | number \| null | Dofollow and nofollow backlinks |
| `metrics.referring_domains` | number \| null | Websites that link to it |
| `metrics.ai_visibility` | number \| null | Visibility in AI answers, 0–100 |
| `top_country` | string \| null | Country that sends the most organic traffic |
| `top_rankings` | object[] | Keywords that bring the most traffic, up to 10: keyword, position, url, volume, monthly_traffic, difficulty, cpc_usd and intents |

## When you are charged

$0.0124 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=semrush.domains.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/semrush/domains/get?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/semrush/domains/get",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/semrush/domains/get?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "semrush.domains.get",
  "params": {
    "domain": "nike.com"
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
      "id": "example.com",
      "platform": "semrush",
      "url": "https://example.com",
      "country": "US",
      "top_country": "US",
      "metrics": {
        "authority_score": 55,
        "monthly_traffic": 98000,
        "keywords": 12000,
        "traffic_value_usd": 41000,
        "paid_traffic": 1200,
        "paid_keywords": 40,
        "paid_traffic_cost_usd": 900,
        "backlinks": 52000,
        "dofollow_backlinks": 40000,
        "nofollow_backlinks": 12000,
        "referring_domains": 3400,
        "ai_visibility": 21
      },
      "top_rankings": [
        {
          "keyword": "hiking backpack",
          "position": 2,
          "url": "https://example.com/backpacks",
          "volume": 40000,
          "monthly_traffic": 5200,
          "difficulty": 48,
          "cpc_usd": 0.9,
          "intents": [
            "commercial"
          ]
        }
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "semrush.domains.get",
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

- [Semrush keyword overview](https://feedmcp.com/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0124

## Questions

### How much does the Semrush website overview endpoint cost?

$0.0124 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

For a website pass its main domain, such as nike.com; for a keyword pass the keyword, with country to pick the country.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `semrush.domains.get`.

---

HTML version: https://feedmcp.com/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/semrush/domains/get/](https://feedmcp.com/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
