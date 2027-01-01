---
title: "Temu product API: $0.01 a call | FeedMCP"
description: "One Temu product: title, price, list price, rating, review count, units sold, category, price and stock of each variant, specs, images, video, and the shop's rating, followers and total sales. $0.01 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/temu/products/get/"
---
[Data APIs](../../../apis.md) / [Temu](../../temu.md)


# Temu product API

One Temu product: title, price, list price, rating, review count, units sold, category, price and stock of each variant, specs, images, video, and the shop's rating, followers and total sales.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/temu/products/get` |
| ID | `temu.products.get` |
| Price | **$0.01** / call |
| Returns | One Product object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> US store only. A product that does not exist can end in a timeout, which is free. `sold_count` is a rounded figure. Temu prices change quickly, so search and product prices can differ; trust the product endpoint.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Product ID (the number after goods_id= or -g-) |
| `url` | string | <span class="nw">one of</span> | Product link |

## Returned fields

`data.item` is one Product object, with the same fields on every platform:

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
| `variants[].image` | string \| null | Picture of this variant |
| `brand` | string \| null | Brand |
| `in_stock` | boolean \| null | In stock or not |
| `shop.url` | string | Link of the shop or seller |
| `shop.products` | number | Items the shop or seller lists |
| `attributes` | {name, value}[] | Product specs, such as {"name": "Material", "value": "Stainless steel"}; the variant name on JD.com variants |
| `videos` | string[] | Product videos (Temu, Shopee, AliExpress and Alibaba.com product endpoints) |

## When you are charged

$0.01 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=temu.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/temu/products/get?id=601099525507315" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/temu/products/get",
    params={"id": "601099525507315"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/temu/products/get?id=601099525507315", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "temu.products.get",
  "params": {
    "id": "601099525507315"
  },
  "max_price": "0.01"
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
      "id": "601099525507315",
      "platform": "temu",
      "url": "https://www.temu.com/goods.html?goods_id=601099525507315",
      "title": "Water bottle 16oz",
      "rating": 4.8,
      "review_count": 1795,
      "sold_count": 63182,
      "category": "Hydration & Filtration",
      "shop": {
        "id": "149516955499",
        "name": "Trail Outfitters",
        "rating": 4.8,
        "followers": 739,
        "products": 10,
        "sold_count": 700000,
        "url": "https://www.temu.com/mall.html?mall_id=149516955499"
      },
      "country": "US",
      "images": [
        "https://img.kwcdn.com/a.jpg"
      ],
      "price": {
        "amount": 6.88,
        "original": 47.39,
        "currency": "USD"
      },
      "description": null,
      "brand": null,
      "in_stock": true,
      "variants": [
        {
          "id": "17592256129664",
          "options": {
            "Color": "White"
          },
          "price": 6.89,
          "original": 47.39,
          "stock": 105,
          "in_stock": true,
          "image": "https://img.kwcdn.com/b.jpg"
        }
      ],
      "attributes": [
        {
          "name": "Capacity",
          "value": "1L And Below"
        }
      ],
      "videos": [
        "https://goods-vod.kwcdn.com/a.mp4"
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "temu.products.get",
    "platform": "temu",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.01",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Temu endpoints

- [Temu search](https://feedmcp.com/apis/temu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the Temu product endpoint cost?

$0.01 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after goods_id= or -g- in a product link; the link itself works too.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `temu.products.get`.

---

HTML version: https://feedmcp.com/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/temu/products/get/](https://feedmcp.com/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
