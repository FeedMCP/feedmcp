---
title: "Walmart product reviews API: $0.006 a call | FeedMCP"
description: "A Walmart product's buyer reviews: title, text, stars, date, helpful votes and verified purchase, up to 40 in one call, with no further pages. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/walmart/products/reviews/list/"
---
[Data APIs](../../../../apis.md) / [Walmart](../../../walmart.md)


# Walmart product reviews API

A Walmart product's buyer reviews: title, text, stars, date, helpful votes and verified purchase, up to 40 in one call, with no further pages.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/walmart/products/reviews/list` |
| ID | `walmart.products.reviews.list` |
| Price | **$0.006** / call |
| Returns | A page of Comment objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Up to 40 in one call, with no further pages. Dates have no time, and reviewer names are usually missing. Usually 9–14 seconds.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Product ID (the number after /ip/) |
| `url` | string | <span class="nw">one of</span> | Product link |

## Returned fields

`data.items` is a list of Comment objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Comment ID |
| `platform` | string | Platform |
| `text` | string \| null | Comment text |
| `created_at` | string \| null | Posted at, ISO 8601, UTC |
| `author.id` | string \| null | Commenter ID (none for WeChat comments) |
| `author.name` | string \| null | Commenter name |
| `likes` | number \| null | Likes (score on Reddit, reactions on Facebook) |
| `reply_count` | number \| null | Replies |
| `replies_token` | string \| null | Token for this comment’s replies (YouTube only; pass it to the replies endpoint) |
| `rating` | number \| null | Stars, 1–5 (product reviews only) |
| `variant` | string \| null | Variant bought (product reviews only) |
| `images` | string[] | Buyer photos (product reviews only) |
| `verified_purchase` | boolean \| null | Verified purchase (TikTok Shop, Amazon, Walmart and Shopee reviews) |
| `title` | string | Review title (Amazon, Walmart and Google Shopping) |

## When you are charged

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=walmart.products.reviews.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/walmart/products/reviews/list?id=785624932" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/walmart/products/reviews/list",
    params={"id": "785624932"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/walmart/products/reviews/list?id=785624932", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "walmart.products.reviews.list",
  "params": {
    "id": "785624932"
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
        "id": "450063181",
        "platform": "walmart",
        "title": "Great bottle 1",
        "text": "Keeps water cold all day.",
        "created_at": "2026-11-17T00:00:00.000Z",
        "author": null,
        "likes": 1,
        "reply_count": null,
        "rating": 5,
        "images": [],
        "verified_purchase": true
      },
      {
        "id": "450063182",
        "platform": "walmart",
        "title": "Great bottle 2",
        "text": "Keeps water cold all day.",
        "created_at": "2026-11-17T00:00:00.000Z",
        "author": null,
        "likes": 1,
        "reply_count": null,
        "rating": 5,
        "images": [],
        "verified_purchase": true
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "walmart.products.reviews.list",
    "platform": "walmart",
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

## Other Walmart endpoints

- [Walmart search](https://feedmcp.com/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Walmart product](https://feedmcp.com/apis/walmart/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Walmart category products](https://feedmcp.com/apis/walmart/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Walmart product reviews endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after /ip/ in a product link; a category is the number at the end of a browse link, such as 3944_1089430_37807; the links themselves work too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `walmart.products.reviews.list`.

---

HTML version: https://feedmcp.com/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/walmart/products/reviews/list/](https://feedmcp.com/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
