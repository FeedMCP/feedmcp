---
title: "AliExpress search API: $0.006 a call | FeedMCP"
description: "Search AliExpress products by keyword: title, price, list price, rating, units sold and images, by sales or price, about 20 in one call, with no further pages. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/aliexpress/products/search/"
---
[Data APIs](../../../apis.md) / [AliExpress](../../aliexpress.md)


# AliExpress search API

Search AliExpress products by keyword: title, price, list price, rating, units sold and images, by sales or price, about 20 in one call, with no further pages.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/aliexpress/products/search` |
| ID | `aliexpress.products.search` |
| Price | **$0.006** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Priced in USD, as shown to new visitors who are not signed in, so the product endpoint can differ. `sold_count` is a rounded figure. Rating, list price and sales are null when AliExpress does not show them; items tagged `New-user free gift` have no price. Usually 6–16 seconds.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
| `sort` | `default` / `sales` / `price_asc` / `price_desc` | no | Order: default, sales, price_asc or price_desc; default `default` |
| `min_price` | integer | no | Lowest price (USD) |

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
| `sponsored` | boolean | Sponsored placement or not (Amazon category products, AliExpress and Alibaba.com search) |
| `tags` | string[] | Promotion, service or product labels |

## When you are charged

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=aliexpress.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/aliexpress/products/search?keyword=wireless+earbuds" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/aliexpress/products/search",
    params={"keyword": "wireless earbuds"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/aliexpress/products/search?keyword=wireless+earbuds", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "aliexpress.products.search",
  "params": {
    "keyword": "wireless earbuds"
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
        "id": "1005008148860951",
        "platform": "aliexpress",
        "url": "https://www.aliexpress.com/item/1005008148860951.html",
        "title": "Wireless earbuds 1",
        "rating": 4.4,
        "review_count": null,
        "sold_count": 10000,
        "category": null,
        "shop": null,
        "country": null,
        "images": [
          "https://ae-pic-a1.aliexpress-media.com/kf/a.jpg"
        ],
        "price": {
          "amount": 4.09,
          "original": 8.89,
          "currency": "USD"
        },
        "tags": [],
        "sponsored": false
      },
      {
        "id": "1005008148860952",
        "platform": "aliexpress",
        "url": "https://www.aliexpress.com/item/1005008148860952.html",
        "title": "Wireless earbuds 2",
        "rating": 4.4,
        "review_count": null,
        "sold_count": 10000,
        "category": null,
        "shop": null,
        "country": null,
        "images": [
          "https://ae-pic-a1.aliexpress-media.com/kf/a.jpg"
        ],
        "price": {
          "amount": 4.09,
          "original": 8.89,
          "currency": "USD"
        },
        "tags": [],
        "sponsored": false
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "aliexpress.products.search",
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

- [AliExpress product](https://feedmcp.com/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [AliExpress product reviews](https://feedmcp.com/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the AliExpress search endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after /item/ in a product link; the link itself works too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `aliexpress.products.search`.

---

HTML version: https://feedmcp.com/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/aliexpress/products/search/](https://feedmcp.com/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
