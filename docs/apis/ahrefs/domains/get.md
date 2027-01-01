---
title: "Ahrefs website overview API: $0.0116 a call | FeedMCP"
description: "Ahrefs figures for a website: Domain Rating (DR), monthly organic traffic, what that traffic would cost in ads, backlinks and referring domains. $0.0116 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/ahrefs/domains/get/"
---
[Data APIs](../../../apis.md) / [Ahrefs](../../ahrefs.md)


# Ahrefs website overview API

Ahrefs figures for a website: Domain Rating (DR), monthly organic traffic, what that traffic would cost in ads, backlinks and referring domains.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/ahrefs/domains/get` |
| ID | `ahrefs.domains.get` |
| Price | **$0.0116** / call |
| Returns | One Website object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Traffic is an Ahrefs estimate and will not match Semrush or Similarweb, so compare figures from one source. A website it does not know returns 404, free of charge. Usually 3–10 seconds.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `domain` | string | yes | Domain of the website, such as nike.com; a link from the site works too. Subdomains are measured on their own; a leading www. is dropped |

## Returned fields

`data.item` is one Website object, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Domain; pass it to the other website endpoints |
| `platform` | string | Where the figures come from: similarweb, ahrefs, semrush or seo |
| `url` | string | Link to the site |
| `metrics.domain_rating` | number \| null | Ahrefs Domain Rating (DR), 0–100 |
| `metrics.monthly_traffic` | number \| null | Monthly organic search traffic (estimate) |
| `metrics.traffic_value_usd` | number \| null | What that organic traffic would cost in ads each month, in US dollars |
| `metrics.backlinks` | number \| null | Backlinks |
| `metrics.referring_domains` | number \| null | Websites that link to it |

## When you are charged

$0.0116 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=ahrefs.domains.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/ahrefs/domains/get?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/ahrefs/domains/get",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/ahrefs/domains/get?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "ahrefs.domains.get",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.0116"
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
      "platform": "ahrefs",
      "url": "https://example.com",
      "metrics": {
        "domain_rating": 72,
        "monthly_traffic": 120000,
        "traffic_value_usd": 38000,
        "backlinks": 45000,
        "referring_domains": 3200
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "ahrefs.domains.get",
    "platform": "ahrefs",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0116",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Ahrefs endpoints

- [Ahrefs backlinks](https://feedmcp.com/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0233
- [Ahrefs keyword difficulty](https://feedmcp.com/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0124
- [Ahrefs keyword ideas](https://feedmcp.com/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0086

## Questions

### How much does the Ahrefs website overview endpoint cost?

$0.0116 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

For a website pass its domain, such as nike.com; for a keyword pass the keyword, with country to pick the country.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `ahrefs.domains.get`.

---

HTML version: https://feedmcp.com/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/ahrefs/domains/get/](https://feedmcp.com/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
