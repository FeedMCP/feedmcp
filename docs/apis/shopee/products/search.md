---
title: "Shopee search API: $0.0099 a call | FeedMCP"
description: "Search Shopee products by keyword: title, price, image and location, in 8 stores (Singapore, Malaysia, Thailand, Philippines, Vietnam, Indonesia, Taiwan and Brazil), with price range and order; returns the first 20. Units sold and rating are missing in most stores; Brazil has them. $0.0099 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/shopee/products/search/"
---
[Data APIs](../../../apis.md) / [Shopee](../../shopee.md)


# Shopee search API

Search Shopee products by keyword: title, price, image and location, in 8 stores (Singapore, Malaysia, Thailand, Philippines, Vietnam, Indonesia, Taiwan and Brazil), with price range and order; returns the first 20. Units sold and rating are missing in most stores; Brazil has them.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/shopee/products/search` |
| ID | `shopee.products.search` |
| Price | **$0.0099** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Usually 10–35 seconds, so set a 60-second timeout. It returns the first 20 with no further pages; change the keyword, order or price range for more. Prices are in the currency of the country store. Units sold and rating are currently given only for Brazil; the shop name is in [product content](https://feedmcp.com/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Keyword; the local language finds more |
| `country` | `SG` / `MY` / `TH` / `PH` / `VN` / `ID` / `TW` / `BR` | no | Shopee country store, default SG (Singapore); default `SG` |
| `sort` | `default` / `sales` / `latest` / `price_asc` / `price_desc` | no | Order: default, sales, latest, price_asc or price_desc; default `default` |
| `min_price` | integer | no | Lowest price (the store's currency) |
| `max_price` | integer | no | Highest price (the store's currency) |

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
| `location` | string \| null | Where the item is |

## When you are charged

$0.0099 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=shopee.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/shopee/products/search?keyword=water+bottle" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/shopee/products/search",
    params={"keyword": "water bottle"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/shopee/products/search?keyword=water+bottle", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "shopee.products.search",
  "params": {
    "keyword": "water bottle"
  },
  "max_price": "0.0099"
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
        "id": "365724912.932946033",
        "platform": "shopee",
        "url": "https://shopee.sg/product/365724912/932946033",
        "title": "Water bottle 1",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "365724912",
          "name": null
        },
        "country": "SG",
        "images": [
          "https://down-sg.img.susercontent.com/file/a"
        ],
        "price": {
          "amount": 10,
          "original": null,
          "currency": "SGD"
        },
        "location": "Overseas"
      },
      {
        "id": "365724912.932946034",
        "platform": "shopee",
        "url": "https://shopee.sg/product/365724912/932946034",
        "title": "Water bottle 2",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "365724912",
          "name": null
        },
        "country": "SG",
        "images": [
          "https://down-sg.img.susercontent.com/file/a"
        ],
        "price": {
          "amount": 10,
          "original": null,
          "currency": "SGD"
        },
        "location": "Overseas"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "shopee.products.search",
    "platform": "shopee",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0099",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Shopee endpoints

- [Shopee product content](https://feedmcp.com/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Shopee product reviews](https://feedmcp.com/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0203

## Questions

### How much does the Shopee search endpoint cost?

$0.0099 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is written as shop ID.item ID, such as 365724912.9329460325: it is the id in search results, and goes together with country; a product link is simpler and sets the country store.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `shopee.products.search`.

---

HTML version: https://feedmcp.com/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/shopee/products/search/](https://feedmcp.com/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
