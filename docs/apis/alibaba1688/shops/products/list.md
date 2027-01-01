---
title: "1688 shop products API: $0.025 a call | FeedMCP"
description: "What a 1688 shop sells: title, price, list price, minimum order, units sold, listing date and image, by sales, price or newest, 40 a page, up to 10 pages. $0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/alibaba1688/shops/products/list/"
---
[Data APIs](../../../../apis.md) / [1688](../../../alibaba1688.md)


# 1688 shop products API

What a 1688 shop sells: title, price, list price, minimum order, units sold, listing date and image, by sales, price or newest, 40 a page, up to 10 pages.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/alibaba1688/shops/products/list` |
| ID | `alibaba1688.shops.products.list` |
| Price | **$0.025** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 40 a page, up to 10 pages. `posted_at` is when the product was listed. A product link is slower than a member ID, so set a 60-second timeout. The order carries over from the first page when paging.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Seller member ID (id from the 1688 shop endpoint, usually starts with b2b-), or the ID of one of the shop's products |
| `url` | string | <span class="nw">one of</span> | Shop link that contains memberId=, or the link of one of the shop's products |
| `sort` | `default` / `sales` / `price_asc` / `price_desc` / `latest` | no | Order: default, sales, price_asc, price_desc or latest; default `default` |
| `cursor` | string | no | Pagination cursor. Leave it out for the first page; pass page.next_cursor for the next. Each page is billed on its own |

## Returned fields

`data.items` is a list of Product objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Product ID; pass it to the product and review endpoints |
| `platform` | string | Platform: tiktok, xiaohongshu, douyin, kuaishou, jd, taobao, alibaba1688, pinduoduo, xianyu, dewu, amazon, ebay, etsy, temu, shopee, aliexpress, walmart, alibaba, google_shopping, shopify or facebook |
| `url` | string \| null | Product page link |
| `title` | string \| null | Product title |
| `images` | string[] | Product images (the main image only in lists) |
| `price.amount` | number \| null | Price |
| `price.original` | number \| null | List price (only when discounted) |
| `price.currency` | string \| null | Currency, such as USD |
| `rating` | number \| null | Rating out of 5 |
| `review_count` | number \| null | Reviews |
| `sold_count` | number \| null | Units sold |
| `category` | string \| null | The most specific category |
| `shop.id` | string \| null | Shop ID; on TikTok Shop, 1688, Pinduoduo, Xianyu and Amazon, pass it to the shop's product list |
| `shop.name` | string \| null | Shop name |
| `shop.rating` | number \| null | Shop rating (product endpoints, Amazon and Google Shopping offers, and Etsy) |
| `shop.followers` | number \| null | Shop followers (product endpoint only) |
| `shop.sold_count` | number \| null | Shop units sold (product endpoint only) |
| `country` | string \| null | Country store, such as US |
| `description` | string \| null | Description (product endpoints and Shopify store products) |
| `variants[].options` | object | Variant options, such as {"Color": "Black"} (product endpoints and Shopify store products) |
| `variants[].price` | number \| null | Price of this variant; list price in original, currency as in price.currency |
| `variants[].stock` | number \| null | Units in stock for this variant |
| `min_order / unit` | number / string | Minimum order and its unit (1688 and Alibaba.com) |
| `posted_at` | string \| null | When it was listed |
| `rank` | number | Position on the list, counted on across pages |

## When you are charged

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=alibaba1688.shops.products.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/alibaba1688/shops/products/list?id=b2b-221305055870519f50" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/alibaba1688/shops/products/list",
    params={"id": "b2b-221305055870519f50"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/alibaba1688/shops/products/list?id=b2b-221305055870519f50", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "alibaba1688.shops.products.list",
  "params": {
    "id": "b2b-221305055870519f50"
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
        "id": "695940119761",
        "platform": "alibaba1688",
        "url": "https://detail.1688.com/offer/695940119761.html",
        "title": "户外便携保温杯 1",
        "rating": null,
        "review_count": null,
        "sold_count": 164,
        "category": null,
        "shop": {
          "id": "b2b-221305055870519f50",
          "name": null
        },
        "country": "CN",
        "images": [
          "https://cbu01.alicdn.com/img/a.jpg"
        ],
        "price": {
          "amount": 25,
          "original": null,
          "currency": "CNY"
        },
        "min_order": 1,
        "unit": "个",
        "posted_at": "2025-12-21T03:17:00.000Z",
        "rank": 1
      },
      {
        "id": "695940119762",
        "platform": "alibaba1688",
        "url": "https://detail.1688.com/offer/695940119762.html",
        "title": "户外便携保温杯 2",
        "rating": null,
        "review_count": null,
        "sold_count": 164,
        "category": null,
        "shop": {
          "id": "b2b-221305055870519f50",
          "name": null
        },
        "country": "CN",
        "images": [
          "https://cbu01.alicdn.com/img/a.jpg"
        ],
        "price": {
          "amount": 25,
          "original": null,
          "currency": "CNY"
        },
        "min_order": 1,
        "unit": "个",
        "posted_at": "2025-12-21T03:17:00.000Z",
        "rank": 2
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "alibaba1688.shops.products.list",
    "platform": "alibaba1688",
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

## Other 1688 endpoints

- [1688 product search](https://feedmcp.com/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [1688 product](https://feedmcp.com/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [1688 product reviews](https://feedmcp.com/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [1688 image search](https://feedmcp.com/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [1688 shop](https://feedmcp.com/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [1688 factory search](https://feedmcp.com/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [1688 factory products](https://feedmcp.com/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0079
- [1688 factory profile](https://feedmcp.com/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the 1688 shop products endpoint cost?

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after /offer/ in a product link; the link itself works too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `alibaba1688.shops.products.list`.

---

HTML version: https://feedmcp.com/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/alibaba1688/shops/products/list/](https://feedmcp.com/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
