---
title: "JD.com product reviews API: $0.025 a call | FeedMCP"
description: "A JD.com product's buyer reviews: text, stars, time, variant bought, images, videos and follow-up review, filterable by positive, negative, with photos or with follow-up, about 10 a page, page by page. $0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/jd/products/reviews/list/"
---
[Data APIs](../../../../apis.md) / [JD.com](../../../jd.md)


# JD.com product reviews API

A JD.com product's buyer reviews: text, stars, time, variant bought, images, videos and follow-up review, filterable by positive, negative, with photos or with follow-up, about 10 a page, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/jd/products/reviews/list` |
| ID | `jd.products.reviews.list` |
| Price | **$0.025** / call |
| Returns | A page of Comment objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> About 10 a page, times converted from Beijing time to UTC; names are masked by JD. No reviews returns an empty list, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Product ID (the number after item.jd.com/) |
| `url` | string | <span class="nw">one of</span> | Product link |
| `filter` | `all` / `positive` / `neutral` / `negative` / `with_photos` / `with_videos` / `with_followup` | no | Which reviews: all, positive, neutral, negative, with_photos, with_videos or with_followup; default `all` |
| `sort` | `default` / `latest` | no | Order: default or latest; default `default` |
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
| `location` | string | Reviewer's province or country (JD.com, 1688, Amazon and AliExpress) |
| `follow_up` | {text, created_at} | Follow-up review (JD.com and AliExpress, when the buyer wrote one) |

## When you are charged

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=jd.products.reviews.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/jd/products/reviews/list?id=100428822668" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/jd/products/reviews/list",
    params={"id": "100428822668"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/jd/products/reviews/list?id=100428822668", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "jd.products.reviews.list",
  "params": {
    "id": "100428822668"
  },
  "max_price": "0.025"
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
        "id": "107032660253679531",
        "platform": "jd",
        "text": "保温效果不错 1",
        "created_at": "2026-12-07T04:17:40.000Z",
        "author": {
          "id": null,
          "name": "得***杯"
        },
        "likes": 1,
        "reply_count": 0,
        "rating": 5,
        "variant": "深空灰 500ml",
        "images": [
          "https://img30.360buyimg.com/n0/jfs/t1/a.jpg"
        ],
        "videos": [],
        "location": "浙江",
        "follow_up": {
          "text": "用了两周，杯盖有点松",
          "created_at": "2026-12-19T03:56:28.000Z"
        }
      },
      {
        "id": "107032660253679532",
        "platform": "jd",
        "text": "保温效果不错 2",
        "created_at": "2026-12-07T04:17:40.000Z",
        "author": {
          "id": null,
          "name": "得***杯"
        },
        "likes": 2,
        "reply_count": 0,
        "rating": 4,
        "variant": "深空灰 500ml",
        "images": [
          "https://img30.360buyimg.com/n0/jfs/t1/a.jpg"
        ],
        "videos": [],
        "location": "浙江",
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
    "endpoint": "jd.products.reviews.list",
    "platform": "jd",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.025",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other JD.com endpoints

- [JD.com product search](https://feedmcp.com/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [JD.com product](https://feedmcp.com/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [JD.com product variants](https://feedmcp.com/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0038 per item ($0.0038–0.076 a call)
- [JD.com shop products](https://feedmcp.com/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0079
- [JD.com product description images](https://feedmcp.com/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025

## Questions

### How much does the JD.com product reviews endpoint cost?

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after item.jd.com/ in a product link; the link itself works too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `jd.products.reviews.list`.

---

HTML version: https://feedmcp.com/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/jd/products/reviews/list/](https://feedmcp.com/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
