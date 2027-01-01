---
title: "Dewu (POIZON) product price API: $0.025 a call | FeedMCP"
description: "One Dewu product: lowest and highest price, official retail price, style code, brand, category, every size and images. Prices are in CNY from Dewu in China; the price and stock of each size are not included. $0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/dewu/products/get/"
---
[Data APIs](../../../apis.md) / [Dewu (POIZON)](../../dewu.md)


# Dewu (POIZON) product price API

One Dewu product: lowest and highest price, official retail price, style code, brand, category, every size and images. Prices are in CNY from Dewu in China; the price and stock of each size are not included.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/dewu/products/get` |
| ID | `dewu.products.get` |
| Price | **$0.025** / call |
| Returns | One Product object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Prices are in CNY from Dewu in China. `price.amount` is the lowest across sizes and `price.max` the highest; `price.original` is the official retail price, filled only when it is above the lowest; `attributes` also lists it with the style code. Units sold, rating and stock per size are not included. A wrong product ID or a price that cannot be read right now returns an error, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Product ID (SPU, the number after spuId= in a product link) |
| `url` | string | <span class="nw">one of</span> | Product link or share link (dewu.com, dw4.co) |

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
| `price.max` | number | Top of the price range (Taobao, 1688, Xianyu, Dewu and AliExpress product endpoints, Alibaba.com and Shopify, when variants or quantities differ in price; amount is the lowest) |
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
| `brand` | string \| null | Brand |
| `options` | {name, values}[] | Variant options (Douyin, Dewu, Etsy, Shopee and Alibaba.com, without a price for each) |
| `attributes` | {name, value}[] | Product specs, such as {"name": "Material", "value": "Stainless steel"}; the variant name on JD.com variants |

## When you are charged

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=dewu.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/dewu/products/get?id=1237613" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/dewu/products/get",
    params={"id": "1237613"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/dewu/products/get?id=1237613", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "dewu.products.get",
  "params": {
    "id": "1237613"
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
    "item": {
      "id": "1237613",
      "platform": "dewu",
      "url": "https://m.dewu.com/router/product/ProductDetail?spuId=1237613",
      "title": "低帮板鞋 黑白",
      "rating": null,
      "review_count": null,
      "sold_count": null,
      "category": "板鞋",
      "shop": null,
      "country": "CN",
      "images": [
        "https://cdn.poizon.com/pro-img/origin-img/a.jpg"
      ],
      "price": {
        "amount": 471,
        "original": 749,
        "currency": "CNY",
        "max": 874
      },
      "brand": "某某",
      "attributes": [
        {
          "name": "货号",
          "value": "AB1234-100"
        },
        {
          "name": "官方发售价",
          "value": "749"
        }
      ],
      "options": [
        {
          "name": "尺码",
          "values": [
            "39",
            "40",
            "41",
            "42"
          ]
        }
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "dewu.products.get",
    "platform": "dewu",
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

## Other Dewu (POIZON) endpoints

- [Dewu (POIZON) search](https://feedmcp.com/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0159
- [Dewu (POIZON) price by size](https://feedmcp.com/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Dewu (POIZON) product price endpoint cost?

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A Dewu product ID (SPU) is the number after spuId= in a product link; the product link or a share link works too. Product search returns international-store IDs: use those with the price-by-size endpoint, which also gives the matching SPU.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `dewu.products.get`.

---

HTML version: https://feedmcp.com/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/dewu/products/get/](https://feedmcp.com/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
