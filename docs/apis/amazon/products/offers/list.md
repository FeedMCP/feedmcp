---
title: "Amazon offers API: $0.025 a call | FeedMCP"
description: "Every seller of one Amazon US product: price, condition, who ships it, delivery note, seller rating and positive feedback, and which one holds the Buy Box, about 10 at a time. $0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/amazon/products/offers/list/"
---
[Data APIs](../../../../apis.md) / [Amazon](../../../amazon.md)


# Amazon offers API

Every seller of one Amazon US product: price, condition, who ships it, delivery note, seller rating and positive feedback, and which one holds the Buy Box, about 10 at a time.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/amazon/products/offers/list` |
| ID | `amazon.products.offers.list` |
| Price | **$0.025** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> US store only, in USD without shipping. The seller with `buy_box` true holds the Buy Box and comes first. `shop.id` works for the seller’s products; items sold by Amazon itself or Amazon Resale have no seller ID. A product nobody is selling returns an empty list, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Product ID: the ASIN (10 characters after /dp/) |
| `url` | string | <span class="nw">one of</span> | amazon.com product link |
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
| `shop.url` | string | Link of the shop or seller |
| `shop.review_count` | number | Reviews or feedback the shop or seller has |
| `shop.good_rate` | number | Positive feedback rate of the shop or seller, 0–1 (eBay, AliExpress product endpoint and Amazon offers) |
| `condition` | string \| null | Condition, as the platform words it |
| `buy_box` | boolean \| null | Whether this seller holds the Buy Box (Amazon offers only); null when it was not marked this time |
| `shipping` | {fee, from, text} | Shipping fee, origin and note; a fee of 0 is free shipping |

## When you are charged

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=amazon.products.offers.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/amazon/products/offers/list?id=B07J2Z5DBM" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/amazon/products/offers/list",
    params={"id": "B07J2Z5DBM"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/amazon/products/offers/list?id=B07J2Z5DBM", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "amazon.products.offers.list",
  "params": {
    "id": "B07J2Z5DBM"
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
    "items": [
      {
        "id": "B07J2Z5DBM",
        "platform": "amazon",
        "url": "https://www.amazon.com/dp/B07J2Z5DBM",
        "title": null,
        "images": [],
        "price": {
          "amount": 17.99,
          "original": null,
          "currency": "USD"
        },
        "condition": "New",
        "buy_box": true,
        "shop": {
          "id": "A1B2C3D4E5F6G7",
          "name": "Trail Outfitters",
          "rating": 5,
          "review_count": 31716,
          "good_rate": 0.99
        },
        "shipping": {
          "fee": 0,
          "from": "Amazon.com",
          "text": "FREE delivery Tuesday, January 5"
        },
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "country": "US"
      },
      {
        "id": "B07J2Z5DBM",
        "platform": "amazon",
        "url": "https://www.amazon.com/dp/B07J2Z5DBM",
        "title": null,
        "images": [],
        "price": {
          "amount": 12.49,
          "original": null,
          "currency": "USD"
        },
        "condition": "Used - Good",
        "buy_box": false,
        "shop": {
          "id": null,
          "name": "Amazon Resale",
          "rating": null,
          "review_count": null,
          "good_rate": null
        },
        "shipping": {
          "fee": null,
          "from": "Amazon.com",
          "text": "Delivery January 6 - 9"
        },
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "country": "US"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "amazon.products.offers.list",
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
- [Amazon price history](https://feedmcp.com/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [Amazon product stock](https://feedmcp.com/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0087
- [Amazon seller products](https://feedmcp.com/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Amazon product reviews](https://feedmcp.com/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Amazon best sellers](https://feedmcp.com/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Amazon category products](https://feedmcp.com/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03

## Questions

### How much does the Amazon offers endpoint cost?

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the ASIN: the 10 letters and digits after /dp/ in a product link; the link itself works too, and sets the country store. A seller ID starts with A and follows seller= or me= in a link.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `amazon.products.offers.list`.

---

HTML version: https://feedmcp.com/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/amazon/products/offers/list/](https://feedmcp.com/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
