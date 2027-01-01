---
title: "Amazon product stock API: $0.0087 a call | FeedMCP"
description: "How many units the default seller of an Amazon US product has left right now: the exact count when it can be counted, a lower bound when the seller limits purchases or has 999 or more, plus the purchase limit. No title or price. $0.0087 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/amazon/products/stock/get/"
---
[Data APIs](../../../../apis.md) / [Amazon](../../../amazon.md)


# Amazon product stock API

How many units the default seller of an Amazon US product has left right now: the exact count when it can be counted, a lower bound when the seller limits purchases or has 999 or more, plus the purchase limit. No title or price.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/amazon/products/stock/get` |
| ID | `amazon.products.stock.get` |
| Price | **$0.0087** / call |
| Returns | One Product object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Returns the Product object with only `id`, `url` and the stock fields filled in. US store only for now. It covers the default seller, not every seller added up. Read `stock` when it can be counted; when the seller limits purchases or has 999 or more, `stock` is null and `stock_at_least` applies. Without an Add to Cart button both are null and `warnings` says so. Set a 60-second timeout.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Product ID: the ASIN (10 characters after /dp/); for a product with variants, the ASIN of one variant |
| `url` | string | <span class="nw">one of</span> | amazon.com product link |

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
| `in_stock` | boolean \| null | In stock or not |
| `stock` | number \| null | Total units in stock; for this variant on JD.com variants, and what the default seller has left on Amazon |
| `stock_at_least` | number \| null | At least this many left when the exact count cannot be read (the seller limits purchases, or has 999 or more); stock is then null |
| `purchase_limit` | number \| null | Most units one buyer can order; null when there is no limit |

## When you are charged

$0.0087 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=amazon.products.stock.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/amazon/products/stock/get?id=B0BN72FYFG" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/amazon/products/stock/get",
    params={"id": "B0BN72FYFG"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/amazon/products/stock/get?id=B0BN72FYFG", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "amazon.products.stock.get",
  "params": {
    "id": "B0BN72FYFG"
  },
  "max_price": "0.0087"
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
      "title": null,
      "images": [],
      "price": {
        "amount": null,
        "original": null,
        "currency": null
      },
      "rating": null,
      "review_count": null,
      "sold_count": null,
      "category": null,
      "shop": null,
      "country": "US",
      "stock": 19,
      "stock_at_least": null,
      "purchase_limit": null,
      "in_stock": true
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "amazon.products.stock.get",
    "platform": "amazon",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0087",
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
- [Amazon offers](https://feedmcp.com/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [Amazon seller products](https://feedmcp.com/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Amazon product reviews](https://feedmcp.com/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Amazon best sellers](https://feedmcp.com/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Amazon category products](https://feedmcp.com/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03

## Questions

### How much does the Amazon product stock endpoint cost?

$0.0087 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the ASIN: the 10 letters and digits after /dp/ in a product link; the link itself works too, and sets the country store. A seller ID starts with A and follows seller= or me= in a link.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `amazon.products.stock.get`.

---

HTML version: https://feedmcp.com/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/amazon/products/stock/get/](https://feedmcp.com/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
