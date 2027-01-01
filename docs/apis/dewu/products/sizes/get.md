---
title: "Dewu (POIZON) price by size API: $0.003 a call | FeedMCP"
description: "Price and availability of every size of one product on POIZON, Dewu's international store, plus the highest price, style code, brand, release date, specs and images. Prices are in Korean won; the spu_id it returns works with the Dewu product price endpoint for the price in CNY. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/dewu/products/sizes/get/"
---
[Data APIs](../../../../apis.md) / [Dewu (POIZON)](../../../dewu.md)


# Dewu (POIZON) price by size API

Price and availability of every size of one product on POIZON, Dewu's international store, plus the highest price, style code, brand, release date, specs and images. Prices are in Korean won; the spu_id it returns works with the Dewu product price endpoint for the price in CNY.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/dewu/products/sizes/get` |
| ID | `dewu.products.sizes.get` |
| Price | **$0.003** / call |
| Returns | One Product object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Prices are in Korean won from the international store. `price.amount` is the lowest now and `price.max` the highest; the price and availability of each size are in `variants`, and sizes out of stock have a null price. Sizes are written as the platform shows them. A wrong ID returns 404, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | International-store product ID (id from the Dewu search); SPU numbers from Dewu in China do not work |
| `url` | string | <span class="nw">one of</span> | poizon.com product link |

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
| `variants[].in_stock` | boolean \| null | This variant in stock or not (Dewu price by size and Shopee) |
| `brand` | string \| null | Brand |
| `in_stock` | boolean \| null | In stock or not |
| `collect_count` | number \| null | Favorites (Dewu price by size only) |
| `spu_id` | string \| null | Product ID on Dewu in China; pass it to the [Dewu product endpoint](https://feedmcp.com/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) for the price in CNY |
| `attributes` | {name, value}[] | Product specs, such as {"name": "Material", "value": "Stainless steel"}; the variant name on JD.com variants |
| `detail_images` | string[] | Pictures in the product description |

## When you are charged

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=dewu.products.sizes.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/dewu/products/sizes/get?id=61043872" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/dewu/products/sizes/get",
    params={"id": "61043872"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/dewu/products/sizes/get?id=61043872", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "dewu.products.sizes.get",
  "params": {
    "id": "61043872"
  },
  "max_price": "0.003"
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
      "id": "61043872",
      "platform": "dewu",
      "url": "https://kr.poizon.com/product/61043872",
      "title": "Low-top Sneakers",
      "rating": null,
      "review_count": null,
      "sold_count": null,
      "category": "Sneakers",
      "shop": null,
      "country": "KR",
      "images": [
        "https://cdn-img.poizonapp.com/a.jpg"
      ],
      "price": {
        "amount": 93340,
        "original": null,
        "currency": "KRW",
        "max": 163900
      },
      "spu_id": "22585",
      "brand": "Brand",
      "in_stock": true,
      "collect_count": 4200,
      "variants": [
        {
          "id": "135504542",
          "options": {
            "Size": "220"
          },
          "price": 95700,
          "original": null,
          "stock": null,
          "in_stock": true
        },
        {
          "id": "135504544",
          "options": {
            "Size": "225"
          },
          "price": null,
          "original": null,
          "stock": null,
          "in_stock": false
        }
      ],
      "attributes": [
        {
          "name": "Style code",
          "value": "AB1234-100"
        },
        {
          "name": "Release date",
          "value": "2018-02-01"
        },
        {
          "name": "Upper Material",
          "value": "Leather"
        }
      ],
      "detail_images": []
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "dewu.products.sizes.get",
    "platform": "dewu",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.003",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Dewu (POIZON) endpoints

- [Dewu (POIZON) search](https://feedmcp.com/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0159
- [Dewu (POIZON) product price](https://feedmcp.com/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025

## Questions

### How much does the Dewu (POIZON) price by size endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A Dewu product ID (SPU) is the number after spuId= in a product link; the product link or a share link works too. Product search returns international-store IDs: use those with the price-by-size endpoint, which also gives the matching SPU.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `dewu.products.sizes.get`.

---

HTML version: https://feedmcp.com/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/dewu/products/sizes/get/](https://feedmcp.com/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
