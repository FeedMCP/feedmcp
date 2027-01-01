---
title: "Taobao product search API: $0.0209 a call | FeedMCP"
description: "Search Taobao and Tmall products by keyword: title, price after coupon, list price, shop, location, Tmall or not, free shipping and image, about 20 a page, up to 50 pages. Most prices are affiliate prices after coupon, often below the product page; for the page price, look the id up with the Taobao product endpoint. $0.0209 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/taobao/products/search/"
---
[Data APIs](../../../apis.md) / [Taobao](../../taobao.md)


# Taobao product search API

Search Taobao and Tmall products by keyword: title, price after coupon, list price, shop, location, Tmall or not, free shipping and image, about 20 a page, up to 50 pages. Most prices are affiliate prices after coupon, often below the product page; for the page price, look the id up with the Taobao product endpoint.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/taobao/products/search` |
| ID | `taobao.products.search` |
| Price | **$0.0209** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Most products come with an affiliate price after coupon (`price.basis` is promotion), often well below the product page, so check with the [Taobao product endpoint](https://feedmcp.com/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) before comparing prices. Units sold and rating are not given, and there is no price filter or sorting. The tags 天猫 and 包邮 mean Tmall and free shipping. About 20 a page, up to 50 pages; no results, no charge.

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
| `price.basis` | string \| null | Which price amount is (Taobao search only): promotion is the affiliate price after coupon, page the product-page price, and list means only the list price was found, so amount is null |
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
| `rank` | number | Position on the list, counted on across pages |
| `tags` | string[] | Promotion, service or product labels |

## When you are charged

$0.0209 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=taobao.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/taobao/products/search?keyword=%E8%93%9D%E7%89%99%E8%80%B3%E6%9C%BA" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/taobao/products/search",
    params={"keyword": "蓝牙耳机"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/taobao/products/search?keyword=%E8%93%9D%E7%89%99%E8%80%B3%E6%9C%BA", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "taobao.products.search",
  "params": {
    "keyword": "蓝牙耳机"
  },
  "max_price": "0.0209"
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
        "id": "1074398024201",
        "platform": "taobao",
        "url": "https://item.taobao.com/item.htm?id=1074398024201",
        "title": "无线蓝牙耳机 长续航 1",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": null,
          "name": "某某旗舰店"
        },
        "country": "CN",
        "images": [
          "https://img.alicdn.com/bao/uploaded/a.jpg"
        ],
        "price": {
          "amount": 45.9,
          "original": 79.9,
          "currency": "CNY",
          "basis": "promotion"
        },
        "location": "广东 东莞",
        "rank": 1,
        "tags": [
          "天猫",
          "包邮"
        ]
      },
      {
        "id": "1074398024202",
        "platform": "taobao",
        "url": "https://item.taobao.com/item.htm?id=1074398024202",
        "title": "无线蓝牙耳机 长续航 2",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": null,
          "name": "某某旗舰店"
        },
        "country": "CN",
        "images": [
          "https://img.alicdn.com/bao/uploaded/a.jpg"
        ],
        "price": {
          "amount": 45.9,
          "original": 79.9,
          "currency": "CNY",
          "basis": "promotion"
        },
        "location": "广东 东莞",
        "rank": 2,
        "tags": [
          "天猫",
          "包邮"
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
    "endpoint": "taobao.products.search",
    "platform": "taobao",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0209",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Taobao endpoints

- [Taobao product](https://feedmcp.com/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.007

## Questions

### How much does the Taobao product search endpoint cost?

$0.0209 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after id= in a Taobao or Tmall product link; the link itself or an e.tb.cn share link works too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `taobao.products.search`.

---

HTML version: https://feedmcp.com/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/taobao/products/search/](https://feedmcp.com/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
