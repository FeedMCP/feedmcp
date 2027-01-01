---
title: "AliExpress product reviews API: $0.006 a call | FeedMCP"
description: "An AliExpress product's buyer reviews: English translation and original text, stars, date, variant bought, buyer country, photos, helpful votes and follow-up review, 20 a page, page by page. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/aliexpress/products/reviews/list/"
---
[Data APIs](../../../../apis.md) / [AliExpress](../../../aliexpress.md)


# AliExpress product reviews API

An AliExpress product's buyer reviews: English translation and original text, stars, date, variant bought, buyer country, photos, helpful votes and follow-up review, 20 a page, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/aliexpress/products/reviews/list` |
| ID | `aliexpress.products.reviews.list` |
| Price | **$0.006** / call |
| Returns | A page of Comment objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `text` is the English translation AliExpress provides, with the original in `original_text`; reviews written in English only have `text`. Names are masked by AliExpress, and dates have no time.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Product ID (the number after /item/) |
| `url` | string | <span class="nw">one of</span> | Product link |
| `cursor` | string | no | Pagination cursor. Leave it out for the first page; pass page.next_cursor for the next. Each page is billed on its own |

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
| `original_text` | string | The review as written; AliExpress only, when text is an English translation |
| `location` | string | Reviewer's province or country (JD.com, 1688, Amazon and AliExpress) |
| `follow_up` | {text, created_at} | Follow-up review (JD.com and AliExpress, when the buyer wrote one) |

## When you are charged

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=aliexpress.products.reviews.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/aliexpress/products/reviews/list?id=1005008148860952" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/aliexpress/products/reviews/list",
    params={"id": "1005008148860952"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/aliexpress/products/reviews/list?id=1005008148860952", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "aliexpress.products.reviews.list",
  "params": {
    "id": "1005008148860952"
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
        "id": "60098940583325161",
        "platform": "aliexpress",
        "text": "Arrived quickly and works well 1",
        "created_at": "2026-11-17T00:00:00.000Z",
        "author": {
          "id": null,
          "name": "U***r"
        },
        "likes": 2,
        "reply_count": null,
        "rating": 5,
        "variant": "Color:black",
        "images": [
          "https://ae-pic-a1.aliexpress-media.com/kf/d.jpg"
        ],
        "location": "US",
        "follow_up": null
      },
      {
        "id": "60098940583325162",
        "platform": "aliexpress",
        "text": "Arrived quickly and works well 2",
        "original_text": "Llegó rápido y funciona bien",
        "created_at": "2026-11-17T00:00:00.000Z",
        "author": {
          "id": null,
          "name": "U***r"
        },
        "likes": 2,
        "reply_count": null,
        "rating": 5,
        "variant": "Color:black",
        "images": [
          "https://ae-pic-a1.aliexpress-media.com/kf/d.jpg"
        ],
        "location": "ES",
        "follow_up": null
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "aliexpress.products.reviews.list",
    "platform": "aliexpress",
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

## Other AliExpress endpoints

- [AliExpress search](https://feedmcp.com/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [AliExpress product](https://feedmcp.com/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the AliExpress product reviews endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after /item/ in a product link; the link itself works too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `aliexpress.products.reviews.list`.

---

HTML version: https://feedmcp.com/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/aliexpress/products/reviews/list/](https://feedmcp.com/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
