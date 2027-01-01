---
title: "AliExpress product API: $0.006 a call | FeedMCP"
description: "One AliExpress product: title, description, price, list price, rating, review count, units sold, price and stock of each variant, shipping fee and origin, specs, images, video and store, for the destination country and currency you choose. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/aliexpress/products/get/"
---
[Data APIs](../../../apis.md) / [AliExpress](../../aliexpress.md)


# AliExpress product API

One AliExpress product: title, description, price, list price, rating, review count, units sold, price and stock of each variant, shipping fee and origin, specs, images, video and store, for the destination country and currency you choose.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/aliexpress/products/get` |
| ID | `aliexpress.products.get` |
| Price | **$0.006** / call |
| Returns | One Product object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Usually 10–30 seconds and up to 45, so set a 60-second timeout. `country` is the destination the price and shipping are for; if your country was not available, another is used and `warnings` says so. `sold_count` is a rounded figure.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Product ID (the number after /item/) |
| `url` | string | <span class="nw">one of</span> | Product link |
| `country` | `US` / `GB` / `DE` / `FR` / `ES` / `IT` / `NL` / `PL` / `BR` / `MX` / `CL` / `CA` / `AU` / `JP` / `KR` / `SA` / `AE` / `IL` / `TR` | no | Destination country, default US; price, stock and shipping depend on it; default `US` |
| `currency` | `USD` / `EUR` / `GBP` / `BRL` / `MXN` / `CAD` / `AUD` / `JPY` / `KRW` / `PLN` | no | Currency of the prices, default USD; default `USD` |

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
| `variants[].image` | string \| null | Picture of this variant |
| `stock` | number \| null | Total units in stock; for this variant on JD.com variants, and what the default seller has left on Amazon |
| `shop.url` | string | Link of the shop or seller |
| `shop.good_rate` | number | Positive feedback rate of the shop or seller, 0–1 (eBay, AliExpress product endpoint and Amazon offers) |
| `shop.country` | string | Country of the shop or supplier |
| `attributes` | {name, value}[] | Product specs, such as {"name": "Material", "value": "Stainless steel"}; the variant name on JD.com variants |
| `detail_images` | string[] | Pictures in the product description |
| `videos` | string[] | Product videos (Temu, Shopee, AliExpress and Alibaba.com product endpoints) |
| `shipping` | {fee, from, text} | Shipping fee, origin and note; a fee of 0 is free shipping |

## When you are charged

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=aliexpress.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/aliexpress/products/get?id=1005008148860952" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/aliexpress/products/get",
    params={"id": "1005008148860952"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/aliexpress/products/get?id=1005008148860952", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "aliexpress.products.get",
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
    "item": {
      "id": "1005008148860952",
      "platform": "aliexpress",
      "url": "https://www.aliexpress.com/item/1005008148860952.html",
      "title": "Wireless earbuds",
      "rating": 4.4,
      "review_count": 14440,
      "sold_count": 10000,
      "category": null,
      "shop": {
        "id": "1102790104",
        "name": "Trail Outfitters Store",
        "url": "https://www.aliexpress.com/store/1102790104",
        "rating": null,
        "good_rate": 0.929,
        "country": "China"
      },
      "country": "US",
      "images": [
        "https://ae-pic-a1.aliexpress-media.com/kf/a.jpg"
      ],
      "description": "Bluetooth earbuds with charging case.",
      "price": {
        "amount": 4.09,
        "original": 8.89,
        "currency": "USD",
        "max": 5.29
      },
      "stock": 890,
      "variants": [
        {
          "id": "12000043996448083",
          "options": {
            "Color": "black"
          },
          "price": 4.09,
          "original": 8.89,
          "stock": 890,
          "in_stock": true,
          "image": "https://ae-pic-a1.aliexpress-media.com/kf/b.jpg"
        }
      ],
      "attributes": [
        {
          "name": "Material",
          "value": "ABS"
        }
      ],
      "detail_images": [
        "https://ae-pic-a1.aliexpress-media.com/kf/c.jpg"
      ],
      "videos": [
        "https://video.aliexpress-media.com/a.mp4"
      ],
      "shipping": {
        "fee": 1.99,
        "from": "China",
        "text": "AliExpress Selection Standard Shipping, 8–15 days"
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "aliexpress.products.get",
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
- [AliExpress product reviews](https://feedmcp.com/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the AliExpress product endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after /item/ in a product link; the link itself works too.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `aliexpress.products.get`.

---

HTML version: https://feedmcp.com/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/aliexpress/products/get/](https://feedmcp.com/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
