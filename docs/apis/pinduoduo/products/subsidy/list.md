---
title: "Pinduoduo subsidy check API: $0.0093 a call | FeedMCP"
description: "Whether each of a batch of Pinduoduo products is in the 10-billion subsidy programme (百亿补贴) right now, up to 50 in one call at one price. Only yes or no, without title or price. $0.0093 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/pinduoduo/products/subsidy/list/"
---
[Data APIs](../../../../apis.md) / [Pinduoduo](../../../pinduoduo.md)


# Pinduoduo subsidy check API

Whether each of a batch of Pinduoduo products is in the 10-billion subsidy programme (百亿补贴) right now, up to 50 in one call at one price. Only yes or no, without title or price.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/pinduoduo/products/subsidy/list` |
| ID | `pinduoduo.products.subsidy.list` |
| Price | **$0.0093** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Returns the Product object with only `id`, `url` and `subsidized` filled in; use Pinduoduo product search for the title and price. One product costs the same as 50, so check them together.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `ids` | string | yes | 1–50 product IDs separated by commas (id in pinduoduo.products.search results); product links that contain goods_id= work too |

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
| `subsidized` | boolean \| null | In the 10-billion subsidy programme right now or not (Pinduoduo subsidy check only) |

## When you are charged

$0.0093 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=pinduoduo.products.subsidy.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/pinduoduo/products/subsidy/list?ids=1012790895410%2C1028784850618" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/pinduoduo/products/subsidy/list",
    params={"ids": "1012790895410,1028784850618"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/pinduoduo/products/subsidy/list?ids=1012790895410%2C1028784850618", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "pinduoduo.products.subsidy.list",
  "params": {
    "ids": "1012790895410,1028784850618"
  },
  "max_price": "0.0093"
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
        "id": "1012790895410",
        "platform": "pinduoduo",
        "url": "https://mobile.yangkeduo.com/goods.html?goods_id=1012790895410",
        "title": null,
        "images": [],
        "price": {
          "amount": null,
          "original": null,
          "currency": null
        },
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": null,
        "country": "CN",
        "subsidized": true
      },
      {
        "id": "1028784850618",
        "platform": "pinduoduo",
        "url": "https://mobile.yangkeduo.com/goods.html?goods_id=1028784850618",
        "title": null,
        "images": [],
        "price": {
          "amount": null,
          "original": null,
          "currency": null
        },
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": null,
        "country": "CN",
        "subsidized": false
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "pinduoduo.products.subsidy.list",
    "platform": "pinduoduo",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0093",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Pinduoduo endpoints

- [Pinduoduo product search](https://feedmcp.com/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [Pinduoduo shop products](https://feedmcp.com/apis/pinduoduo/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025

## Questions

### How much does the Pinduoduo subsidy check endpoint cost?

$0.0093 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after goods_id= in a product link; a shop ID is shop.id in search results, or pass a shop link that contains mall_id=.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `pinduoduo.products.subsidy.list`.

---

HTML version: https://feedmcp.com/apis/pinduoduo/products/subsidy/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/pinduoduo/products/subsidy/list/](https://feedmcp.com/apis/pinduoduo/products/subsidy/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
