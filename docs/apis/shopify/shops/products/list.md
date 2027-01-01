---
title: "Shopify store products API: $0.003 a call | FeedMCP"
description: "The whole catalog of a Shopify store, newest first: title, price, compare-at price, every variant with price, SKU and stock, vendor, type, tags, description, images and publish time, up to 100 a page. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/shopify/shops/products/list/"
---
[Data APIs](../../../../apis.md) / [Shopify](../../../shopify.md)


# Shopify store products API

The whole catalog of a Shopify store, newest first: title, price, compare-at price, every variant with price, SKU and stock, vendor, type, tags, description, images and publish time, up to 100 a page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/shopify/shops/products/list` |
| ID | `shopify.shops.products.list` |
| Price | **$0.003** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Prices are in the default currency of the store, not converted for the visitor’s country; `price.currency` is null when the store currency cannot be read. `in_stock` depends on whether any variant can be bought; stock counts are not public. If a store runs its own front end and its address is not recognized, pass its myshopify.com address. An address that is not a Shopify store returns 400, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `store` | string | yes | Store address, such as allbirds.com; the myshopify.com address or store name works too |
| `limit` | integer | no | Items per page, default 20, at most 100 |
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
| `variants[].sku` | string \| null | The store's own SKU (Shopify only) |
| `brand` | string \| null | Brand |
| `in_stock` | boolean \| null | In stock or not |
| `shop.url` | string | Link of the shop or seller |
| `posted_at` | string \| null | When it was listed |
| `rank` | number | Position on the list, counted on across pages |
| `tags` | string[] | Promotion, service or product labels |

## When you are charged

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=shopify.shops.products.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/shopify/shops/products/list?store=allbirds.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/shopify/shops/products/list",
    params={"store": "allbirds.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/shopify/shops/products/list?store=allbirds.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "shopify.shops.products.list",
  "params": {
    "store": "allbirds.com"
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
    "items": [
      {
        "id": "7215632023631",
        "platform": "shopify",
        "url": "https://trail-outfitters.myshopify.com/products/insulated-water-bottle-1",
        "title": "Insulated Water Bottle 1",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": "Bottles",
        "shop": {
          "id": "trail-outfitters",
          "name": "trail-outfitters",
          "url": "https://trail-outfitters.myshopify.com"
        },
        "country": null,
        "images": [
          "https://cdn.shopify.com/s/files/1/a.jpg"
        ],
        "price": {
          "amount": 29,
          "original": 36,
          "currency": "USD",
          "max": 34
        },
        "brand": "Trail Outfitters",
        "description": "Keeps drinks cold for 24 hours.",
        "posted_at": "2026-12-30T15:00:34.000Z",
        "tags": [
          "new",
          "hydration"
        ],
        "in_stock": true,
        "variants": [
          {
            "id": "41315594666061",
            "options": {
              "variant": "24 oz"
            },
            "sku": "TB-24",
            "price": 29,
            "original": 36,
            "stock": null,
            "in_stock": true
          },
          {
            "id": "41315594666071",
            "options": {
              "variant": "32 oz"
            },
            "sku": "TB-32",
            "price": 34,
            "original": null,
            "stock": null,
            "in_stock": false
          }
        ]
      },
      {
        "id": "7215632023632",
        "platform": "shopify",
        "url": "https://trail-outfitters.myshopify.com/products/insulated-water-bottle-2",
        "title": "Insulated Water Bottle 2",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": "Bottles",
        "shop": {
          "id": "trail-outfitters",
          "name": "trail-outfitters",
          "url": "https://trail-outfitters.myshopify.com"
        },
        "country": null,
        "images": [
          "https://cdn.shopify.com/s/files/1/a.jpg"
        ],
        "price": {
          "amount": 29,
          "original": 36,
          "currency": "USD",
          "max": 34
        },
        "brand": "Trail Outfitters",
        "description": "Keeps drinks cold for 24 hours.",
        "posted_at": "2026-12-30T15:00:34.000Z",
        "tags": [
          "new",
          "hydration"
        ],
        "in_stock": true,
        "variants": [
          {
            "id": "41315594666062",
            "options": {
              "variant": "24 oz"
            },
            "sku": "TB-24",
            "price": 29,
            "original": 36,
            "stock": null,
            "in_stock": true
          },
          {
            "id": "41315594666072",
            "options": {
              "variant": "32 oz"
            },
            "sku": "TB-32",
            "price": 34,
            "original": null,
            "stock": null,
            "in_stock": false
          }
        ]
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "shopify.shops.products.list",
    "platform": "shopify",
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

## Other Shopify endpoints

## Questions

### How much does the Shopify store products endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

Pass the store address, such as allbirds.com; its myshopify.com address or store name works too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page, up to 100 a page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `shopify.shops.products.list`.

---

HTML version: https://feedmcp.com/apis/shopify/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/shopify/shops/products/list/](https://feedmcp.com/apis/shopify/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
