---
title: "Walmart search API: $0.006 a call | FeedMCP"
description: "Search Walmart.com products by keyword: title, price, was price, rating, review count, in stock or not, seller, category and image, 20–40 a page. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/walmart/products/search/"
---
[Data APIs](../../../apis.md) / [Walmart](../../walmart.md)


# Walmart search API

Search Walmart.com products by keyword: title, price, was price, rating, review count, in stock or not, seller, category and image, 20–40 a page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/walmart/products/search` |
| ID | `walmart.products.search` |
| Price | **$0.006** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Walmart.com (US) only, priced in USD. 20–40 a page and sometimes a single page, so go by `page.has_more`. Usually 13–16 seconds.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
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
| `in_stock` | boolean \| null | In stock or not |

## When you are charged

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=walmart.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/walmart/products/search?keyword=water+bottle" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/walmart/products/search",
    params={"keyword": "water bottle"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/walmart/products/search?keyword=water+bottle", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "walmart.products.search",
  "params": {
    "keyword": "water bottle"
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
    "items": [
      {
        "id": "785624931",
        "platform": "walmart",
        "url": "https://www.walmart.com/ip/785624931",
        "title": "Insulated water bottle 1",
        "rating": 4.2,
        "review_count": 3652,
        "sold_count": null,
        "category": "Water Bottles",
        "shop": {
          "id": null,
          "name": "Walmart.com"
        },
        "country": "US",
        "images": [
          "https://i5.walmartimages.com/seo/a.jpg"
        ],
        "price": {
          "amount": 16.99,
          "original": 21.98,
          "currency": "USD"
        },
        "in_stock": true
      },
      {
        "id": "785624932",
        "platform": "walmart",
        "url": "https://www.walmart.com/ip/785624932",
        "title": "Insulated water bottle 2",
        "rating": 4.2,
        "review_count": 3652,
        "sold_count": null,
        "category": "Water Bottles",
        "shop": {
          "id": null,
          "name": "Walmart.com"
        },
        "country": "US",
        "images": [
          "https://i5.walmartimages.com/seo/a.jpg"
        ],
        "price": {
          "amount": 16.99,
          "original": 21.98,
          "currency": "USD"
        },
        "in_stock": true
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "walmart.products.search",
    "platform": "walmart",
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

## Other Walmart endpoints

- [Walmart product](https://feedmcp.com/apis/walmart/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Walmart category products](https://feedmcp.com/apis/walmart/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Walmart product reviews](https://feedmcp.com/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the Walmart search endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after /ip/ in a product link; a category is the number at the end of a browse link, such as 3944_1089430_37807; the links themselves work too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `walmart.products.search`.

---

HTML version: https://feedmcp.com/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/walmart/products/search/](https://feedmcp.com/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
