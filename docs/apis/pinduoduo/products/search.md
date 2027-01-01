---
title: "Pinduoduo product search API: $0.025 a call | FeedMCP"
description: "Search Pinduoduo products by keyword: title, group-buy price, price after coupons, units sold, stock, shop, labels and image, by sales or price, 20 a page, up to 10 pages. $0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/pinduoduo/products/search/"
---
[Data APIs](../../../apis.md) / [Pinduoduo](../../pinduoduo.md)


# Pinduoduo product search API

Search Pinduoduo products by keyword: title, group-buy price, price after coupons, units sold, stock, shop, labels and image, by sales or price, 20 a page, up to 10 pages.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/pinduoduo/products/search` |
| ID | `pinduoduo.products.search` |
| Price | **$0.025** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `price.amount` is the group-buy price and `price.after_discount` the price shown after subsidies and coupons. `sold_count` is the rounded figure Pinduoduo shows (such as 446K+).

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword, up to 80 characters |
| `sort` | `default` / `sales` / `price_asc` / `price_desc` | no | Order: default, sales, price_asc or price_desc; default `default` |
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
| `price.after_discount` | number | Lower price than amount: after subsidies and coupons on Pinduoduo search, the flash-sale or subsidy price on JD.com variants, after the coupon on Taobao, or the running promotion on Alibaba.com |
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
| `stock` | number \| null | Total units in stock; for this variant on JD.com variants, and what the default seller has left on Amazon |
| `rank` | number | Position on the list, counted on across pages |
| `tags` | string[] | Promotion, service or product labels |

## When you are charged

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=pinduoduo.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/pinduoduo/products/search?keyword=%E4%BF%9D%E6%B8%A9%E6%9D%AF" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/pinduoduo/products/search",
    params={"keyword": "保温杯"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/pinduoduo/products/search?keyword=%E4%BF%9D%E6%B8%A9%E6%9D%AF", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "pinduoduo.products.search",
  "params": {
    "keyword": "保温杯"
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
        "id": "979246730051",
        "platform": "pinduoduo",
        "url": "https://mobile.yangkeduo.com/goods.html?goods_id=979246730051",
        "title": "316 不锈钢保温杯 1",
        "rating": null,
        "review_count": null,
        "sold_count": 446000,
        "category": null,
        "shop": {
          "id": "506690483",
          "name": "小林户外专卖店"
        },
        "country": "CN",
        "images": [
          "https://img.pddpic.com/a.jpeg"
        ],
        "price": {
          "amount": 34.77,
          "original": null,
          "currency": "CNY",
          "after_discount": 29.47
        },
        "stock": 32448,
        "tags": [
          "正品险"
        ],
        "rank": 1
      },
      {
        "id": "979246730052",
        "platform": "pinduoduo",
        "url": "https://mobile.yangkeduo.com/goods.html?goods_id=979246730052",
        "title": "316 不锈钢保温杯 2",
        "rating": null,
        "review_count": null,
        "sold_count": 446000,
        "category": null,
        "shop": {
          "id": "506690483",
          "name": "小林户外专卖店"
        },
        "country": "CN",
        "images": [
          "https://img.pddpic.com/a.jpeg"
        ],
        "price": {
          "amount": 34.77,
          "original": null,
          "currency": "CNY",
          "after_discount": 29.47
        },
        "stock": 32448,
        "tags": [
          "正品险"
        ],
        "rank": 2
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "pinduoduo.products.search",
    "platform": "pinduoduo",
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

## Other Pinduoduo endpoints

- [Pinduoduo subsidy check](https://feedmcp.com/apis/pinduoduo/products/subsidy/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0093
- [Pinduoduo shop products](https://feedmcp.com/apis/pinduoduo/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025

## Questions

### How much does the Pinduoduo product search endpoint cost?

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after goods_id= in a product link; a shop ID is shop.id in search results, or pass a shop link that contains mall_id=.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `pinduoduo.products.search`.

---

HTML version: https://feedmcp.com/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/pinduoduo/products/search/](https://feedmcp.com/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
