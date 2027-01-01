---
title: "Xianyu listing search API: $0.025 a call | FeedMCP"
description: "Search second-hand listings on Xianyu (Goofish): title, price, location, how many want it, labels, posting time, seller name and image, by newest or price, with a price range, 20 a page, page by page. $0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/xianyu/products/search/"
---
[Data APIs](../../../apis.md) / [Xianyu (Goofish)](../../xianyu.md)


# Xianyu listing search API

Search second-hand listings on Xianyu (Goofish): title, price, location, how many want it, labels, posting time, seller name and image, by newest or price, with a price range, 20 a page, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/xianyu/products/search` |
| ID | `xianyu.products.search` |
| Price | **$0.025** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 20 a page. `location` is usually the province only. New listings show up after about 10 minutes. Popular keywords stop at a platform limit; split them by price range to get more.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword, up to 100 characters; Chinese words match best |
| `sort` | `default` / `latest` / `price_asc` / `price_desc` | no | Order: default, latest, price_asc or price_desc; default `default` |
| `min_price` | integer | no | Lowest price (CNY) |
| `max_price` | integer | no | Highest price (CNY) |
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
| `location` | string \| null | Where the item is |
| `posted_at` | string \| null | When it was listed |
| `want_count` | number \| null | How many people want it (Xianyu only) |
| `tags` | string[] | Promotion, service or product labels |
| `shipping` | {fee, from, text} | Shipping fee, origin and note; a fee of 0 is free shipping |

## When you are charged

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=xianyu.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/xianyu/products/search?keyword=iPhone+15+Pro" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/xianyu/products/search",
    params={"keyword": "iPhone 15 Pro"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/xianyu/products/search?keyword=iPhone+15+Pro", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "xianyu.products.search",
  "params": {
    "keyword": "iPhone 15 Pro"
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
        "id": "1109121691511",
        "platform": "xianyu",
        "url": "https://www.goofish.com/item?id=1109121691511",
        "title": "露营炉具，用过两次 1",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "2200000000001",
          "name": "露营小王"
        },
        "country": "CN",
        "images": [
          "https://img.alicdn.com/bao/uploaded/a.jpg"
        ],
        "price": {
          "amount": 158,
          "original": null,
          "currency": "CNY"
        },
        "location": "江苏",
        "want_count": 11,
        "posted_at": "2026-12-25T16:11:50.000Z",
        "shipping": {
          "fee": 0,
          "from": null,
          "text": null
        },
        "tags": [
          "几乎全新"
        ]
      },
      {
        "id": "1109121691512",
        "platform": "xianyu",
        "url": "https://www.goofish.com/item?id=1109121691512",
        "title": "露营炉具，用过两次 2",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "2200000000001",
          "name": "露营小王"
        },
        "country": "CN",
        "images": [
          "https://img.alicdn.com/bao/uploaded/a.jpg"
        ],
        "price": {
          "amount": 158,
          "original": null,
          "currency": "CNY"
        },
        "location": "江苏",
        "want_count": 11,
        "posted_at": "2026-12-25T16:11:50.000Z",
        "shipping": {
          "fee": 0,
          "from": null,
          "text": null
        },
        "tags": [
          "几乎全新"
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
    "endpoint": "xianyu.products.search",
    "platform": "xianyu",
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

## Other Xianyu (Goofish) endpoints

- [Xianyu listing](https://feedmcp.com/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [Xianyu seller listings](https://feedmcp.com/apis/xianyu/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Xianyu trending searches](https://feedmcp.com/apis/xianyu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Xianyu listing search endpoint cost?

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A listing ID is the number after goofish.com/item?id= ; the link itself works too. A seller ID is shop.id in listing results.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `xianyu.products.search`.

---

HTML version: https://feedmcp.com/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/xianyu/products/search/](https://feedmcp.com/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
