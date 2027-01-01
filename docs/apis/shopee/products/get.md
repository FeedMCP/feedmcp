---
title: "Shopee product content API: $0.003 a call | FeedMCP"
description: "One Shopee product: title, description, brand, category, which variants are in stock, attributes, images, video and the shop (rating, followers, number of products), in 9 country stores. No price or units sold: use the search for prices. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/shopee/products/get/"
---
[Data APIs](../../../apis.md) / [Shopee](../../shopee.md)


# Shopee product content API

One Shopee product: title, description, brand, category, which variants are in stock, attributes, images, video and the shop (rating, followers, number of products), in 9 country stores. No price or units sold: use the search for prices.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/shopee/products/get` |
| ID | `shopee.products.get` |
| Price | **$0.003** / call |
| Returns | One Product object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Price, units sold and rating are null here; use [Shopee search](https://feedmcp.com/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) for prices. `variants` says whether each variant is in stock, without exact quantities. `id` has to match `country`; with a product link you can ignore that. A product that does not exist returns 404, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Product ID written as shop ID.item ID (id in search results) |
| `url` | string | <span class="nw">one of</span> | Product link (shopee.sg/product/… or …-i.shopID.itemID) |
| `country` | `SG` / `MY` / `TH` / `PH` / `VN` / `ID` / `TW` / `BR` / `MX` | no | Country store the product is in: needed with id; a product link sets it by itself; default `SG` |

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
| `variants[].in_stock` | boolean \| null | This variant in stock or not (Dewu price by size and Shopee) |
| `brand` | string \| null | Brand |
| `in_stock` | boolean \| null | In stock or not |
| `shop.url` | string | Link of the shop or seller |
| `shop.products` | number | Items the shop or seller lists |
| `location` | string \| null | Where the item is |
| `posted_at` | string \| null | When it was listed |
| `tags` | string[] | Promotion, service or product labels |
| `options` | {name, values}[] | Variant options (Douyin, Dewu, Etsy, Shopee and Alibaba.com, without a price for each) |
| `attributes` | {name, value}[] | Product specs, such as {"name": "Material", "value": "Stainless steel"}; the variant name on JD.com variants |
| `videos` | string[] | Product videos (Temu, Shopee, AliExpress and Alibaba.com product endpoints) |

## When you are charged

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=shopee.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/shopee/products/get?id=365724912.9329460325" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/shopee/products/get",
    params={"id": "365724912.9329460325"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/shopee/products/get?id=365724912.9329460325", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "shopee.products.get",
  "params": {
    "id": "365724912.9329460325"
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
      "id": "365724912.9329460325",
      "platform": "shopee",
      "url": "https://shopee.sg/product/365724912/9329460325",
      "title": "Water bottle",
      "rating": null,
      "review_count": null,
      "sold_count": null,
      "category": "Bowls & Feeders",
      "shop": {
        "id": "365724912",
        "name": "Some Shop",
        "url": "https://shopee.sg/shop/365724912",
        "rating": 4.9,
        "followers": 207,
        "products": 76
      },
      "country": "SG",
      "images": [
        "https://down-sg.img.susercontent.com/file/a"
      ],
      "price": {
        "amount": null,
        "original": null,
        "currency": "SGD"
      },
      "description": "Durable and solid.",
      "brand": "Brand",
      "in_stock": true,
      "location": null,
      "posted_at": "2021-03-21T04:23:59.000Z",
      "options": [
        {
          "name": "Color",
          "values": [
            "Green"
          ]
        },
        {
          "name": "Size",
          "values": [
            "3pcs"
          ]
        }
      ],
      "variants": [
        {
          "id": "136438420327",
          "price": null,
          "original": null,
          "stock": null,
          "in_stock": true,
          "options": {
            "Color": "Green",
            "Size": "3pcs"
          }
        }
      ],
      "attributes": [
        {
          "name": "Volume Capacity",
          "value": "30ml"
        }
      ],
      "videos": [],
      "tags": []
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "shopee.products.get",
    "platform": "shopee",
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

## Other Shopee endpoints

- [Shopee search](https://feedmcp.com/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0099
- [Shopee product reviews](https://feedmcp.com/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0203

## Questions

### How much does the Shopee product content endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is written as shop ID.item ID, such as 365724912.9329460325: it is the id in search results, and goes together with country; a product link is simpler and sets the country store.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `shopee.products.get`.

---

HTML version: https://feedmcp.com/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/shopee/products/get/](https://feedmcp.com/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
