---
title: "Amazon category products API: $0.03 a call | FeedMCP"
description: "Products in an Amazon US category: title, price, rating, review count, units bought in the past month, sponsored or not, best-seller rank and image, 24 a page, page by page. $0.03 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/amazon/categories/products/list/"
---
[Data APIs](../../../../apis.md) / [Amazon](../../../amazon.md)


# Amazon category products API

Products in an Amazon US category: title, price, rating, review count, units bought in the past month, sponsored or not, best-seller rank and image, 24 a page, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/amazon/categories/products/list` |
| ID | `amazon.categories.products.list` |
| Price | **$0.03** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 24 a page, US store only. `sold_count` is the rounded "bought in past month" figure (such as 10K+), null when the page shows none. The list includes ads, marked `sponsored`.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `category` | string | <span class="nw">one of</span> | Category slug such as electronics or toys-and-games; for a subcategory use slug/number, such as electronics/281407 |
| `url` | string | <span class="nw">one of</span> | A US best sellers link (/zgbs/… or /gp/bestsellers/…); its category is used |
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
| `sponsored` | boolean | Sponsored placement or not (Amazon category products, AliExpress and Alibaba.com search) |
| `bestseller_ranks` | {rank, category}[] | Best seller rank by category (Amazon only) |
| `tags` | string[] | Promotion, service or product labels |

## When you are charged

$0.03 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=amazon.categories.products.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/amazon/categories/products/list?category=electronics" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/amazon/categories/products/list",
    params={"category": "electronics"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/amazon/categories/products/list?category=electronics", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "amazon.categories.products.list",
  "params": {
    "category": "electronics"
  },
  "max_price": "0.03"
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
        "id": "B08JHCVHT1",
        "platform": "amazon",
        "url": "https://www.amazon.com/dp/B08JHCVHT1",
        "title": "Wireless earbuds 1",
        "rating": 4.4,
        "review_count": 13467,
        "sold_count": 10000,
        "category": null,
        "shop": null,
        "country": "US",
        "images": [
          "https://m.media-amazon.com/images/I/a.jpg"
        ],
        "price": {
          "amount": 24.99,
          "original": null,
          "currency": "USD"
        },
        "bestseller_ranks": [],
        "tags": [],
        "sponsored": true
      },
      {
        "id": "B08JHCVHT2",
        "platform": "amazon",
        "url": "https://www.amazon.com/dp/B08JHCVHT2",
        "title": "Wireless earbuds 2",
        "rating": 4.4,
        "review_count": 13467,
        "sold_count": 10000,
        "category": null,
        "shop": null,
        "country": "US",
        "images": [
          "https://m.media-amazon.com/images/I/a.jpg"
        ],
        "price": {
          "amount": 24.99,
          "original": null,
          "currency": "USD"
        },
        "bestseller_ranks": [
          {
            "rank": 1,
            "category": "Earbuds"
          }
        ],
        "tags": [
          "Best Seller"
        ],
        "sponsored": false
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "amazon.categories.products.list",
    "platform": "amazon",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.03",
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
- [Amazon product stock](https://feedmcp.com/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0087
- [Amazon seller products](https://feedmcp.com/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Amazon product reviews](https://feedmcp.com/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Amazon best sellers](https://feedmcp.com/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the Amazon category products endpoint cost?

$0.03 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the ASIN: the 10 letters and digits after /dp/ in a product link; the link itself works too, and sets the country store. A seller ID starts with A and follows seller= or me= in a link.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `amazon.categories.products.list`.

---

HTML version: https://feedmcp.com/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/amazon/categories/products/list/](https://feedmcp.com/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
