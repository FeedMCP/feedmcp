---
title: "JD.com product variants API: $0.0038 per item | FeedMCP"
description: "One row per variant (SKU) of a JD.com product: variant name, price, flash-sale or subsidy price, in stock or not, stock, purchase limit, delivery promise, image and shop. Billed per variant returned. Charged per item returned: $0.0038 each, at least $0.0038 and at most $0.076 a call; `meta.billing` says what was charged (`items` is the count). An empty result is free. Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/jd/products/skus/list/"
---
[Data APIs](../../../../apis.md) / [JD.com](../../../jd.md)


# JD.com product variants API

One row per variant (SKU) of a JD.com product: variant name, price, flash-sale or subsidy price, in stock or not, stock, purchase limit, delivery promise, image and shop. Billed per variant returned.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/jd/products/skus/list` |
| ID | `jd.products.skus.list` |
| Price | **$0.0038 per item ($0.0038–0.076 a call)** |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Usually 20–45 seconds, so set a 60-second timeout. One row per variant, billed per row; when there are more variants than `limit`, `warnings` says how many. `attributes` holds the variant name. `stock` is null when JD shows no number; go by `in_stock`. `price.after_discount` is the flash-sale or subsidy price, present only when lower than `price.amount`.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Product ID (the number after item.jd.com/); the variant whose ID you pass comes first |
| `url` | string | <span class="nw">one of</span> | Product link |
| `limit` | integer | no | How many variants at most, default 10, up to 20; billed for the variants actually returned |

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
| `brand` | string \| null | Brand |
| `in_stock` | boolean \| null | In stock or not |
| `stock` | number \| null | Total units in stock; for this variant on JD.com variants, and what the default seller has left on Amazon |
| `purchase_limit` | number \| null | Most units one buyer can order; null when there is no limit |
| `shop.self_operated` | boolean | Sold by the platform itself (JD.com only) |
| `tags` | string[] | Promotion, service or product labels |
| `attributes` | {name, value}[] | Product specs, such as {"name": "Material", "value": "Stainless steel"}; the variant name on JD.com variants |
| `shipping` | {fee, from, text} | Shipping fee, origin and note; a fee of 0 is free shipping |

## When you are charged

Charged per item returned: $0.0038 each, at least $0.0038 and at most $0.076 a call; `meta.billing` says what was charged (`items` is the count). An empty result is free. Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=jd.products.skus.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/jd/products/skus/list?id=100428822668" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/jd/products/skus/list",
    params={"id": "100428822668"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/jd/products/skus/list?id=100428822668", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "jd.products.skus.list",
  "params": {
    "id": "100428822668"
  },
  "max_price": "0.076"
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
        "id": "100428822668",
        "platform": "jd",
        "url": "https://item.jd.com/100428822668.html",
        "title": "保温杯 500ml 1",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "1000004123",
          "name": "某某京东自营旗舰店",
          "self_operated": true
        },
        "country": "CN",
        "images": [
          "https://img14.360buyimg.com/a.jpg"
        ],
        "price": {
          "amount": 169,
          "original": null,
          "currency": "CNY"
        },
        "brand": "某某",
        "in_stock": true,
        "stock": null,
        "purchase_limit": 5,
        "attributes": [
          {
            "name": "颜色",
            "value": "灰色"
          },
          {
            "name": "容量",
            "value": "500ml"
          }
        ],
        "tags": [],
        "shipping": {
          "fee": null,
          "from": null,
          "text": "预计明天送达"
        }
      },
      {
        "id": "100428822669",
        "platform": "jd",
        "url": "https://item.jd.com/100428822669.html",
        "title": "保温杯 500ml 2",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "1000004123",
          "name": "某某京东自营旗舰店",
          "self_operated": true
        },
        "country": "CN",
        "images": [
          "https://img14.360buyimg.com/a.jpg"
        ],
        "price": {
          "amount": 169,
          "original": null,
          "currency": "CNY"
        },
        "brand": "某某",
        "in_stock": true,
        "stock": null,
        "purchase_limit": 5,
        "attributes": [
          {
            "name": "颜色",
            "value": "白色"
          },
          {
            "name": "容量",
            "value": "500ml"
          }
        ],
        "tags": [],
        "shipping": {
          "fee": null,
          "from": null,
          "text": "预计明天送达"
        }
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "jd.products.skus.list",
    "platform": "jd",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0076",
      "currency": "USD",
      "balance": "9.99",
      "unit": "item",
      "items": 2,
      "price_per_item": "0.0038"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other JD.com endpoints

- [JD.com product search](https://feedmcp.com/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [JD.com product](https://feedmcp.com/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [JD.com product reviews](https://feedmcp.com/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [JD.com shop products](https://feedmcp.com/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0079
- [JD.com product description images](https://feedmcp.com/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025

## Questions

### How much does the JD.com product variants endpoint cost?

Charged per item returned: $0.0038 each, at least $0.0038 and at most $0.076 a call; `meta.billing` says what was charged (`items` is the count). An empty result is free. Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after item.jd.com/ in a product link; the link itself works too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page, up to 20 a page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `jd.products.skus.list`.

---

HTML version: https://feedmcp.com/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/jd/products/skus/list/](https://feedmcp.com/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
