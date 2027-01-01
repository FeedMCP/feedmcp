---
title: "Taobao product API: $0.007 a call | FeedMCP"
description: "One Taobao or Tmall product: title, page price, price and stock of each variant, images, description pictures and shop name, plus list price, price after coupon, units sold, brand, attributes and location when the page shows them. $0.007 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/taobao/products/get/"
---
[Data APIs](../../../apis.md) / [Taobao](../../taobao.md)


# Taobao product API

One Taobao or Tmall product: title, page price, price and stock of each variant, images, description pictures and shop name, plus list price, price after coupon, units sold, brand, attributes and location when the page shows them.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/taobao/products/get` |
| ID | `taobao.products.get` |
| Price | **$0.007** / call |
| Returns | One Product object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Usually 5–30 seconds, so set a 60-second timeout. Prices are the public ones on the product page, without red packets or member prices shown after sign-in. Taobao usually shows stock up to 200, so 200 can mean 200 or more. Now and then the page price cannot be read; that is free, so try again in half an hour. A removed product returns 404, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Product ID (the number after id= in the product link) |
| `url` | string | <span class="nw">one of</span> | Product link (item.taobao.com or detail.tmall.com) or an e.tb.cn share link |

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
| `price.after_discount` | number | Lower price than amount: after subsidies and coupons on Pinduoduo search, the flash-sale or subsidy price on JD.com variants, after the coupon on Taobao, or the running promotion on Alibaba.com |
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
| `stock` | number \| null | Total units in stock; for this variant on JD.com variants, and what the default seller has left on Amazon |
| `shop.url` | string | Link of the shop or seller |
| `location` | string \| null | Where the item is |
| `attributes` | {name, value}[] | Product specs, such as {"name": "Material", "value": "Stainless steel"}; the variant name on JD.com variants |
| `detail_images` | string[] | Pictures in the product description |

## When you are charged

$0.007 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=taobao.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/taobao/products/get?id=1088354129594" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/taobao/products/get",
    params={"id": "1088354129594"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/taobao/products/get?id=1088354129594", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "taobao.products.get",
  "params": {
    "id": "1088354129594"
  },
  "max_price": "0.007"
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
      "id": "1088354129594",
      "platform": "taobao",
      "url": "https://item.taobao.com/item.htm?id=1088354129594",
      "title": "保温杯 大容量 便携",
      "rating": null,
      "review_count": null,
      "sold_count": null,
      "category": null,
      "shop": {
        "id": null,
        "name": "某某旗舰店",
        "url": null
      },
      "country": "CN",
      "images": [
        "https://img.alicdn.com/imgextra/a.jpg"
      ],
      "price": {
        "amount": 89.8,
        "original": null,
        "currency": "CNY",
        "max": 99.8
      },
      "stock": 400,
      "in_stock": true,
      "brand": null,
      "location": null,
      "variants": [
        {
          "id": "5900000000001",
          "options": {
            "颜色分类": "灰色",
            "容量": "550ML"
          },
          "price": 89.8,
          "original": null,
          "stock": 200,
          "in_stock": true,
          "image": "https://img.alicdn.com/imgextra/s1.jpg"
        },
        {
          "id": "5900000000002",
          "options": {
            "颜色分类": "白色",
            "容量": "750ML"
          },
          "price": 99.8,
          "original": null,
          "stock": 200,
          "in_stock": true,
          "image": null
        }
      ],
      "attributes": [],
      "detail_images": [
        "https://img.alicdn.com/imgextra/d1.jpg"
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "taobao.products.get",
    "platform": "taobao",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.007",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Taobao endpoints

- [Taobao product search](https://feedmcp.com/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0209

## Questions

### How much does the Taobao product endpoint cost?

$0.007 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after id= in a Taobao or Tmall product link; the link itself or an e.tb.cn share link works too.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `taobao.products.get`.

---

HTML version: https://feedmcp.com/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/taobao/products/get/](https://feedmcp.com/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
