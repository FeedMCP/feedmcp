---
title: "JD.com product API: $0.01 a call | FeedMCP"
description: "One JD.com product: title, price, brand, stock, shop, sold by JD or not, the product ID and image of every variant, and specs such as model and barcode; most also have review count, positive rate and service guarantees. $0.01 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/jd/products/get/"
---
[Data APIs](../../../apis.md) / [JD.com](../../jd.md)


# JD.com product API

One JD.com product: title, price, brand, stock, shop, sold by JD or not, the product ID and image of every variant, and specs such as model and barcode; most also have review count, positive rate and service guarantees.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/jd/products/get` |
| ID | `jd.products.get` |
| Price | **$0.01** / call |
| Returns | One Product object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Usually about 10 seconds, occasionally over 40, so set a 60-second timeout. Every variant has its own product ID; look it up with that ID for its price. Review count, positive rate and service guarantees are missing now and then. Products on pre-sale carry the tag 预售 and a null `in_stock`, and occasionally no price. Removed products return 404, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Product ID (the number after item.jd.com/) |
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
| `stock` | number \| null | Total units in stock; for this variant on JD.com variants, and what the default seller has left on Amazon |
| `good_rate` | number \| null | Positive-review rate, 0–1 (JD.com search and product endpoints, Douyin product search and Kuaishou best sellers) |
| `shop.url` | string | Link of the shop or seller |
| `shop.self_operated` | boolean | Sold by the platform itself (JD.com only) |
| `posted_at` | string \| null | When it was listed |
| `tags` | string[] | Promotion, service or product labels |
| `attributes` | {name, value}[] | Product specs, such as {"name": "Material", "value": "Stainless steel"}; the variant name on JD.com variants |
| `shipping` | {fee, from, text} | Shipping fee, origin and note; a fee of 0 is free shipping |

## When you are charged

$0.01 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=jd.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/jd/products/get?id=100428822668" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/jd/products/get",
    params={"id": "100428822668"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/jd/products/get?id=100428822668", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "jd.products.get",
  "params": {
    "id": "100428822668"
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
      "id": "100428822668",
      "platform": "jd",
      "url": "https://item.jd.com/100428822668.html",
      "title": "钛保温杯 500ml",
      "rating": null,
      "review_count": 200000,
      "sold_count": null,
      "category": "水具",
      "shop": {
        "id": "1000004123",
        "name": "某某京东自营旗舰店",
        "url": "https://mall.jd.com/index-1000004123.html",
        "self_operated": true
      },
      "country": "CN",
      "images": [
        "https://img14.360buyimg.com/n12/jfs/t1/a.jpg"
      ],
      "price": {
        "amount": 229,
        "original": null,
        "currency": "CNY"
      },
      "brand": "某某",
      "in_stock": true,
      "stock": null,
      "good_rate": 0.96,
      "variants": [
        {
          "id": "100086872399",
          "options": {
            "款式": "银色 500ml"
          },
          "price": null,
          "original": null,
          "stock": null,
          "image": "https://img14.360buyimg.com/n12/jfs/t1/b.jpg"
        }
      ],
      "attributes": [
        {
          "name": "型号",
          "value": "MB-500"
        },
        {
          "name": "款式",
          "value": "深空灰 500ml"
        },
        {
          "name": "条码",
          "value": "6900000000000"
        },
        {
          "name": "重量",
          "value": "0.4kg"
        },
        {
          "name": "质保",
          "value": "无质保"
        }
      ],
      "tags": [
        "7天价保",
        "破损包退换",
        "7天无理由退货（使用后不支持）"
      ],
      "shipping": {
        "fee": null,
        "from": null,
        "text": "满59元免基础运费"
      },
      "posted_at": "2026-10-22T01:57:11.000Z"
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "jd.products.get",
    "platform": "jd",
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

## Other JD.com endpoints

- [JD.com product search](https://feedmcp.com/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [JD.com product variants](https://feedmcp.com/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0038 per item ($0.0038–0.076 a call)
- [JD.com product reviews](https://feedmcp.com/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [JD.com shop products](https://feedmcp.com/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0079
- [JD.com product description images](https://feedmcp.com/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025

## Questions

### How much does the JD.com product endpoint cost?

$0.01 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after item.jd.com/ in a product link; the link itself works too.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `jd.products.get`.

---

HTML version: https://feedmcp.com/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/jd/products/get/](https://feedmcp.com/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
