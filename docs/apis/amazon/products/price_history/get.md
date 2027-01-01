---
title: "Amazon price history API: $0.025 a call | FeedMCP"
description: "How the price of an Amazon product has moved: one row a day with Buy Box, Amazon, lowest new and lowest new FBA prices, plus the lowest and highest price on record with their dates, and the current price, rating and stock, up to 10 years back. $0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/amazon/products/price_history/get/"
---
[Data APIs](../../../../apis.md) / [Amazon](../../../amazon.md)


# Amazon price history API

How the price of an Amazon product has moved: one row a day with Buy Box, Amazon, lowest new and lowest new FBA prices, plus the lowest and highest price on record with their dates, and the current price, rating and stock, up to 10 years back.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/amazon/products/price_history/get` |
| ID | `amazon.products.price_history.get` |
| Price | **$0.025** / call |
| Returns | One Product object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Usually 10–20 seconds, so set a 60-second timeout. `points` has one row a day and leaves out days without a change, so there are fewer rows than `days`. The lowest and highest prices cover the whole history whatever `days` is; a seller’s pricing mistake can make the lowest look absurd. Products without a record return 404, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Product ID: the ASIN (10 characters after /dp/) |
| `url` | string | <span class="nw">one of</span> | Product link |
| `country` | `US` / `GB` / `DE` / `FR` / `IT` / `ES` / `CA` / `IN` / `JP` | no | Amazon country store, default US; a product link takes precedence; default `US` |
| `days` | integer | no | How many days back, default 180, up to 3650; default `180` |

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
| `brand` | string \| null | Brand |
| `in_stock` | boolean \| null | In stock or not |
| `posted_at` | string \| null | When it was listed |
| `price_history.lowest / highest` | {price, date} | Lowest and highest price on record, with the date (Amazon price history only) |
| `price_history.basis` | string | Which price the lowest and highest are taken from: buy_box, amazon (sold by Amazon), new (lowest third-party new) or new_fba (lowest third-party new, shipped by Amazon) |
| `price_history.points` | {date, buy_box, amazon, new, new_fba}[] | One row a day with the price at the end of that day; days without a change are left out. Null means no such offer at the time, and prices that never existed are left out |
| `price_history.tracked_since / updated_at` | string | When tracking started and when it was last updated |

## When you are charged

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=amazon.products.price_history.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/amazon/products/price_history/get?id=B0BN72FYFG" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/amazon/products/price_history/get",
    params={"id": "B0BN72FYFG"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/amazon/products/price_history/get?id=B0BN72FYFG", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "amazon.products.price_history.get",
  "params": {
    "id": "B0BN72FYFG"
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
      "id": "B0BN72FYFG",
      "platform": "amazon",
      "url": "https://www.amazon.com/dp/B0BN72FYFG",
      "title": "Insulated Water Bottle 24oz",
      "rating": 4.4,
      "review_count": 1136,
      "sold_count": null,
      "category": "Water Bottles",
      "shop": null,
      "country": "US",
      "images": [
        "https://m.media-amazon.com/images/I/a.jpg"
      ],
      "price": {
        "amount": 17.99,
        "original": 29.99,
        "currency": "USD"
      },
      "brand": "Trail Outfitters",
      "in_stock": true,
      "posted_at": "2025-01-02T00:00:00.000Z",
      "price_history": {
        "tracked_since": "2025-01-10T08:00:00.000Z",
        "updated_at": "2025-11-18T09:26:00.000Z",
        "basis": "buy_box",
        "lowest": {
          "price": 17.99,
          "date": "2025-11-18"
        },
        "highest": {
          "price": 24.99,
          "date": "2025-01-10"
        },
        "points": [
          {
            "date": "2025-05-23",
            "buy_box": 24.99,
            "amazon": null,
            "new": 23.5
          },
          {
            "date": "2025-09-01",
            "buy_box": 19.99,
            "amazon": null,
            "new": 23.5
          },
          {
            "date": "2025-10-02",
            "buy_box": 19.99,
            "amazon": 18.99,
            "new": 23.5
          },
          {
            "date": "2025-11-18",
            "buy_box": 17.99,
            "amazon": 18.99,
            "new": 23.5
          }
        ]
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "amazon.products.price_history.get",
    "platform": "amazon",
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

## Other Amazon endpoints

- [Amazon search](https://feedmcp.com/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [Amazon product](https://feedmcp.com/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Amazon offers](https://feedmcp.com/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [Amazon product stock](https://feedmcp.com/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0087
- [Amazon seller products](https://feedmcp.com/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Amazon product reviews](https://feedmcp.com/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Amazon best sellers](https://feedmcp.com/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Amazon category products](https://feedmcp.com/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03

## Questions

### How much does the Amazon price history endpoint cost?

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the ASIN: the 10 letters and digits after /dp/ in a product link; the link itself works too, and sets the country store. A seller ID starts with A and follows seller= or me= in a link.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `amazon.products.price_history.get`.

---

HTML version: https://feedmcp.com/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/amazon/products/price_history/get/](https://feedmcp.com/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
