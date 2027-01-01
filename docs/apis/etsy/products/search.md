---
title: "Etsy search API: $0.006 a call | FeedMCP"
description: "Search Etsy listings: title, price, list price, shop ID, shop rating and review count, and image, by price or newest, in the currency you choose, 20 a page, page by page. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/etsy/products/search/"
---
[Data APIs](../../../apis.md) / [Etsy](../../etsy.md)


# Etsy search API

Search Etsy listings: title, price, list price, shop ID, shop rating and review count, and image, by price or newest, in the currency you choose, 20 a page, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/etsy/products/search` |
| ID | `etsy.products.search` |
| Price | **$0.006** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 20 a page. A search can take over 30 seconds, so set a 60-second timeout. The stars in Etsy search are the shop average, so they are in `shop.rating`; use the listing endpoint for the product rating.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
| `sort` | `default` / `latest` / `price_asc` / `price_desc` | no | Order: default, latest, price_asc or price_desc; default `default` |
| `currency` | `USD` / `EUR` / `GBP` / `CAD` / `AUD` / `JPY` / `NZD` / `SGD` / `HKD` / `CHF` / `SEK` / `NOK` / `DKK` / `INR` / `MXN` / `BRL` | no | Currency of the prices, default USD; default `USD` |
| `min_price` | integer | no | Lowest price (in currency) |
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
| `shop.review_count` | number | Reviews or feedback the shop or seller has |

## When you are charged

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=etsy.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/etsy/products/search?keyword=ceramic+mug" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/etsy/products/search",
    params={"keyword": "ceramic mug"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/etsy/products/search?keyword=ceramic+mug", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "etsy.products.search",
  "params": {
    "keyword": "ceramic mug"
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
        "id": "1385996851",
        "platform": "etsy",
        "url": "https://www.etsy.com/listing/1385996851",
        "title": "Handmade ceramic mug 1",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "5855415",
          "name": null,
          "rating": 4.9,
          "review_count": 417
        },
        "country": null,
        "images": [
          "https://i.etsystatic.com/a.jpg"
        ],
        "price": {
          "amount": 34,
          "original": 40,
          "currency": "USD"
        }
      },
      {
        "id": "1385996852",
        "platform": "etsy",
        "url": "https://www.etsy.com/listing/1385996852",
        "title": "Handmade ceramic mug 2",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "5855415",
          "name": null,
          "rating": 4.9,
          "review_count": 417
        },
        "country": null,
        "images": [
          "https://i.etsystatic.com/a.jpg"
        ],
        "price": {
          "amount": 34,
          "original": 40,
          "currency": "USD"
        }
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "etsy.products.search",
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

- [Etsy listing](https://feedmcp.com/apis/etsy/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Etsy shop listings](https://feedmcp.com/apis/etsy/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Etsy search endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A listing ID is the number after /listing/ in a listing link; a shop takes its name, after /shop/ in the link; the links themselves work too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `etsy.products.search`.

---

HTML version: https://feedmcp.com/apis/etsy/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/etsy/products/search/](https://feedmcp.com/apis/etsy/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
