---
title: "Shopee product reviews API: $0.0203 a call | FeedMCP"
description: "A Shopee product's buyer reviews: stars, text, date, variant bought, photos, video and the seller's reply, about 20 a page, page by page. They run from 5 stars down to 1, so use rating to read the bad ones; many buyers leave stars without text. $0.0203 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/shopee/products/reviews/list/"
---
[Data APIs](../../../../apis.md) / [Shopee](../../../shopee.md)


# Shopee product reviews API

A Shopee product's buyer reviews: stars, text, date, variant bought, photos, video and the seller's reply, about 20 a page, page by page. They run from 5 stars down to 1, so use rating to read the bad ones; many buyers leave stars without text.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/shopee/products/reviews/list` |
| ID | `shopee.products.reviews.list` |
| Price | **$0.0203** / call |
| Returns | A page of Comment objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Mostly 5–10 seconds, over 35 in Indonesia, so set a 60-second timeout. Without `rating` the 5-star reviews come first and the bad ones far behind, so `rating=1` or `2` costs less. When a buyer left stars only, `text` is null and the row still counts. A product without reviews is free.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Product ID written as shop ID.item ID (id in search results) |
| `url` | string | <span class="nw">one of</span> | Product link (shopee.sg/product/… or …-i.shopID.itemID) |
| `country` | `SG` / `MY` / `TH` / `PH` / `VN` / `ID` / `TW` / `BR` / `MX` | no | Country store the product is in: needed with id; a product link sets it by itself; default `SG` |
| `rating` | integer | no | Only reviews with this many stars, 1–5; leave it out for all |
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
| `videos` | string[] | Buyer videos (JD.com and Shopee reviews, when there are any) |
| `seller_reply` | string \| null | Seller's reply (1688 and Shopee, when the platform returns one) |

## When you are charged

$0.0203 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=shopee.products.reviews.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/shopee/products/reviews/list?id=365724912.9329460325" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/shopee/products/reviews/list",
    params={"id": "365724912.9329460325"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/shopee/products/reviews/list?id=365724912.9329460325", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "shopee.products.reviews.list",
  "params": {
    "id": "365724912.9329460325"
  },
  "max_price": "0.0203"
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
        "id": "6985573101",
        "platform": "shopee",
        "text": "Good quality 1",
        "created_at": "2026-12-21T06:09:27.000Z",
        "author": {
          "id": null,
          "name": "a*****b"
        },
        "likes": null,
        "reply_count": null,
        "rating": 4,
        "variant": "WHITE,3pcs",
        "images": [
          "https://down-sg.img.susercontent.com/file/a"
        ],
        "videos": [],
        "verified_purchase": true,
        "seller_reply": null
      },
      {
        "id": "6985573102",
        "platform": "shopee",
        "text": "Good quality 2",
        "created_at": "2026-12-21T06:09:27.000Z",
        "author": {
          "id": null,
          "name": "a*****b"
        },
        "likes": null,
        "reply_count": null,
        "rating": 4,
        "variant": "WHITE,3pcs",
        "images": [
          "https://down-sg.img.susercontent.com/file/a"
        ],
        "videos": [],
        "verified_purchase": true,
        "seller_reply": null
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "shopee.products.reviews.list",
    "platform": "shopee",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0203",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Shopee endpoints

- [Shopee search](https://feedmcp.com/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0099
- [Shopee product content](https://feedmcp.com/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Shopee product reviews endpoint cost?

$0.0203 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is written as shop ID.item ID, such as 365724912.9329460325: it is the id in search results, and goes together with country; a product link is simpler and sets the country store.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `shopee.products.reviews.list`.

---

HTML version: https://feedmcp.com/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/shopee/products/reviews/list/](https://feedmcp.com/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
