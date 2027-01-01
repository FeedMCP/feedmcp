---
title: "JD.com product search API: $0.03 a call | FeedMCP"
description: "Search JD.com products by keyword: title, price, review count, positive-review rate, shop, JD-operated or not, promotion and image, 20 a page, page by page. $0.03 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/jd/products/search/"
---
[Data APIs](../../../apis.md) / [JD.com](../../jd.md)


# JD.com product search API

Search JD.com products by keyword: title, price, review count, positive-review rate, shop, JD-operated or not, promotion and image, 20 a page, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/jd/products/search` |
| ID | `jd.products.search` |
| Price | **$0.03** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 20 a page, billed per page. `review_count` is the rounded figure JD shows (such as 200K+); new products may have a null review count and positive-review rate.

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
| `good_rate` | number \| null | Positive-review rate, 0–1 (JD.com search and product endpoints, Douyin product search and Kuaishou best sellers) |
| `shop.url` | string | Link of the shop or seller |
| `shop.self_operated` | boolean | Sold by the platform itself (JD.com only) |
| `tags` | string[] | Promotion, service or product labels |

## When you are charged

$0.03 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=jd.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/jd/products/search?keyword=%E4%BF%9D%E6%B8%A9%E6%9D%AF" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/jd/products/search",
    params={"keyword": "保温杯"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/jd/products/search?keyword=%E4%BF%9D%E6%B8%A9%E6%9D%AF", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "jd.products.search",
  "params": {
    "keyword": "保温杯"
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
        "id": "100428822661",
        "platform": "jd",
        "url": "https://item.jd.com/100428822661.html",
        "title": "钛保温杯 500ml 1",
        "rating": null,
        "review_count": 200000,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "1000004123",
          "name": "户外京东自营旗舰店",
          "url": "https://mall.jd.com/index-1000004123.html",
          "self_operated": true
        },
        "country": "CN",
        "images": [
          "https://img14.360buyimg.com/n1/a.jpg"
        ],
        "price": {
          "amount": 229,
          "original": null,
          "currency": "CNY"
        },
        "good_rate": 0.96,
        "tags": [
          "赠品"
        ]
      },
      {
        "id": "100428822662",
        "platform": "jd",
        "url": "https://item.jd.com/100428822662.html",
        "title": "钛保温杯 500ml 2",
        "rating": null,
        "review_count": 200000,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "1000004123",
          "name": "户外京东自营旗舰店",
          "url": "https://mall.jd.com/index-1000004123.html",
          "self_operated": true
        },
        "country": "CN",
        "images": [
          "https://img14.360buyimg.com/n1/a.jpg"
        ],
        "price": {
          "amount": 229,
          "original": null,
          "currency": "CNY"
        },
        "good_rate": 0.96,
        "tags": [
          "赠品"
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
    "endpoint": "jd.products.search",
    "platform": "jd",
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

## Other JD.com endpoints

- [JD.com product](https://feedmcp.com/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [JD.com product variants](https://feedmcp.com/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0038 per item ($0.0038–0.076 a call)
- [JD.com product reviews](https://feedmcp.com/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [JD.com shop products](https://feedmcp.com/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0079
- [JD.com product description images](https://feedmcp.com/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025

## Questions

### How much does the JD.com product search endpoint cost?

$0.03 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after item.jd.com/ in a product link; the link itself works too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `jd.products.search`.

---

HTML version: https://feedmcp.com/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/jd/products/search/](https://feedmcp.com/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
