---
title: "Xianyu seller listings API: $0.003 a call | FeedMCP"
description: "What one Xianyu (Goofish) seller has for sale: title, price, wants, free shipping or not, condition and other labels, image, and how many items are listed in all, 10 a page, up to 20 pages. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/xianyu/sellers/products/list/"
---
[Data APIs](../../../../apis.md) / [Xianyu (Goofish)](../../../xianyu.md)


# Xianyu seller listings API

What one Xianyu (Goofish) seller has for sale: title, price, wants, free shipping or not, condition and other labels, image, and how many items are listed in all, 10 a page, up to 20 pages.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/xianyu/sellers/products/list` |
| ID | `xianyu.sellers.products.list` |
| Price | **$0.003** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Usually 15–35 seconds, so set a 60-second timeout. 10 a page, up to 20 pages. `shop.products` is how many items the seller has listed, null when the platform does not say. A seller with nothing for sale returns an empty list, free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Seller ID (shop.id in Xianyu listing results) |
| `url` | string | <span class="nw">one of</span> | Seller page link (goofish.com/personal?userId=…) |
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
| `shop.products` | number | Items the shop or seller lists |
| `want_count` | number \| null | How many people want it (Xianyu only) |
| `tags` | string[] | Promotion, service or product labels |
| `shipping` | {fee, from, text} | Shipping fee, origin and note; a fee of 0 is free shipping |

## When you are charged

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=xianyu.sellers.products.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/xianyu/sellers/products/list?id=2206493766012" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/xianyu/sellers/products/list",
    params={"id": "2206493766012"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/xianyu/sellers/products/list?id=2206493766012", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "xianyu.sellers.products.list",
  "params": {
    "id": "2206493766012"
  },
  "max_price": "0.003"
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
          "id": "2206493766012",
          "name": null,
          "url": null,
          "products": 62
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
        "want_count": 12,
        "shipping": null,
        "tags": []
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
          "id": "2206493766012",
          "name": null,
          "url": null,
          "products": 62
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
        "want_count": 12,
        "shipping": null,
        "tags": []
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "xianyu.sellers.products.list",
    "platform": "xianyu",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.003",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Xianyu (Goofish) endpoints

- [Xianyu listing search](https://feedmcp.com/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [Xianyu listing](https://feedmcp.com/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [Xianyu trending searches](https://feedmcp.com/apis/xianyu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Xianyu seller listings endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A listing ID is the number after goofish.com/item?id= ; the link itself works too. A seller ID is shop.id in listing results.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `xianyu.sellers.products.list`.

---

HTML version: https://feedmcp.com/apis/xianyu/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/xianyu/sellers/products/list/](https://feedmcp.com/apis/xianyu/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
