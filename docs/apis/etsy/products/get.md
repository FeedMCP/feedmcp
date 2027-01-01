---
title: "Etsy listing API: $0.006 a call | FeedMCP"
description: "One Etsy listing: title, description, price, list price, stock, rating, review count, variant options, tags, images, category, ships-from country and shop. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/etsy/products/get/"
---
[Data APIs](../../../apis.md) / [Etsy](../../etsy.md)


# Etsy listing API

One Etsy listing: title, description, price, list price, stock, rating, review count, variant options, tags, images, category, ships-from country and shop.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/etsy/products/get` |
| ID | `etsy.products.get` |
| Price | **$0.006** / call |
| Returns | One Product object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `options` lists the variants; some sellers put the price in the option name. A few listings have no price, rating or variants.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Listing ID (the number after /listing/) |
| `url` | string | <span class="nw">one of</span> | Listing link |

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
| `stock` | number \| null | Total units in stock; for this variant on JD.com variants, and what the default seller has left on Amazon |
| `tags` | string[] | Promotion, service or product labels |
| `options` | {name, values}[] | Variant options (Douyin, Dewu, Etsy, Shopee and Alibaba.com, without a price for each) |
| `shipping` | {fee, from, text} | Shipping fee, origin and note; a fee of 0 is free shipping |

## When you are charged

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=etsy.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/etsy/products/get?id=1385996853" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/etsy/products/get",
    params={"id": "1385996853"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/etsy/products/get?id=1385996853", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "etsy.products.get",
  "params": {
    "id": "1385996853"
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
      "id": "1385996853",
      "platform": "etsy",
      "url": "https://www.etsy.com/listing/1385996853",
      "title": "Handmade ceramic mug",
      "rating": 4.9,
      "review_count": 848,
      "sold_count": null,
      "category": "Drinkware",
      "shop": {
        "id": "5855415",
        "name": "TrailMiaPottery"
      },
      "country": null,
      "images": [
        "https://i.etsystatic.com/a.jpg"
      ],
      "price": {
        "amount": 34,
        "original": 40,
        "currency": "USD"
      },
      "description": "Wheel-thrown stoneware mug, dishwasher safe.",
      "stock": 17,
      "options": [
        {
          "name": "Color",
          "values": [
            "Forest",
            "Ocean"
          ]
        }
      ],
      "tags": [
        "Ceramic Mug",
        "Coffee Mug"
      ],
      "shipping": {
        "fee": null,
        "from": "US",
        "text": null
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "etsy.products.get",
    "platform": "etsy",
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

## Other Etsy endpoints

- [Etsy search](https://feedmcp.com/apis/etsy/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Etsy shop listings](https://feedmcp.com/apis/etsy/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Etsy listing endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A listing ID is the number after /listing/ in a listing link; a shop takes its name, after /shop/ in the link; the links themselves work too.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `etsy.products.get`.

---

HTML version: https://feedmcp.com/apis/etsy/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/etsy/products/get/](https://feedmcp.com/apis/etsy/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
