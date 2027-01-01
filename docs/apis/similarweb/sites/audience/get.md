---
title: "Similarweb website audience API: $0.006 a call | FeedMCP"
description: "Who visits a website: gender split, age groups, the categories, topics and sites they also visit, and how its search traffic splits into organic and paid. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/similarweb/sites/audience/get/"
---
[Data APIs](../../../../apis.md) / [Similarweb](../../../similarweb.md)


# Similarweb website audience API

Who visits a website: gender split, age groups, the categories, topics and sites they also visit, and how its search traffic splits into organic and paid.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/similarweb/sites/audience/get` |
| ID | `similarweb.sites.audience.get` |
| Price | **$0.006** / call |
| Returns | A page of Breakdown objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Usually 10–20 seconds, and over 30 when there is no data, so set a 60-second timeout. `gender`, `age` and `search_traffic` have shares; `interest`, `topic` and `site` are ranked lists only. Small sites have no data; that returns 404 and is free.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `domain` | string | yes | Domain of the website, such as nike.com; a link from the site works too. Subdomains are measured on their own; a leading www. is dropped |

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

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=similarweb.sites.audience.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/similarweb/sites/audience/get?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/similarweb/sites/audience/get",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/similarweb/sites/audience/get?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "similarweb.sites.audience.get",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.006"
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
        "platform": "similarweb",
        "dimension": "gender",
        "title": "Gender",
        "summary": null,
        "items": [
          {
            "label": "male",
            "value": null,
            "share": 0.55
          },
          {
            "label": "female",
            "value": null,
            "share": 0.45
          }
        ]
      },
      {
        "platform": "similarweb",
        "dimension": "age",
        "title": "Age",
        "summary": null,
        "items": [
          {
            "label": "25-34",
            "value": null,
            "share": 0.4
          },
          {
            "label": "35-44",
            "value": null,
            "share": 0.25
          },
          {
            "label": "18-24",
            "value": null,
            "share": 0.2
          },
          {
            "label": "45-54",
            "value": null,
            "share": 0.1
          },
          {
            "label": "55+",
            "value": null,
            "share": 0.05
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
    "endpoint": "similarweb.sites.audience.get",
    "platform": "similarweb",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.006",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Similarweb endpoints

- [Similarweb website traffic](https://feedmcp.com/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Similarweb similar sites](https://feedmcp.com/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Similarweb website audience endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

Pass the domain of a website, such as nike.com; any link from the site works too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `similarweb.sites.audience.get`.

---

HTML version: https://feedmcp.com/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/similarweb/sites/audience/get/](https://feedmcp.com/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
