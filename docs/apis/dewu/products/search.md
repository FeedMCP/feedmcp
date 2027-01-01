---
title: "Dewu (POIZON) search API: $0.0159 a call | FeedMCP"
description: "Search POIZON, Dewu's international store, by keyword or style code: English title, style code, brand, category, release date, lowest price, units sold and image, 20 a page, page by page. Prices are in Korean won; keywords work in Chinese and English. $0.0159 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/dewu/products/search/"
---
[Data APIs](../../../apis.md) / [Dewu (POIZON)](../../dewu.md)


# Dewu (POIZON) search API

Search POIZON, Dewu's international store, by keyword or style code: English title, style code, brand, category, release date, lowest price, units sold and image, 20 a page, page by page. Prices are in Korean won; keywords work in Chinese and English.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/dewu/products/search` |
| ID | `dewu.products.search` |
| Price | **$0.0159** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Results come from POIZON, Dewu's international store, with prices in Korean won, which differ from Dewu in China. The `id` is an international-store ID and does not work for Chinese prices: pass it to [price by size](https://feedmcp.com/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis), and use the `spu_id` it returns for the price in CNY. Style code and release date are in `attributes`. No results, no charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Keyword or style code, such as nike dunk low or DD1391-100, up to 120 characters |
| `sort` | `default` / `sales` / `latest` / `price_asc` / `price_desc` | no | Order: default, sales, latest (newest release first), price_asc or price_desc; default `default` |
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
| `brand` | string \| null | Brand |
| `attributes` | {name, value}[] | Product specs, such as {"name": "Material", "value": "Stainless steel"}; the variant name on JD.com variants |

## When you are charged

$0.0159 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=dewu.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/dewu/products/search?keyword=%E7%A9%BA%E5%86%9B%E4%B8%80%E5%8F%B7" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/dewu/products/search",
    params={"keyword": "空军一号"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/dewu/products/search?keyword=%E7%A9%BA%E5%86%9B%E4%B8%80%E5%8F%B7", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "dewu.products.search",
  "params": {
    "keyword": "空军一号"
  },
  "max_price": "0.0159"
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
        "id": "61043871",
        "platform": "dewu",
        "url": "https://kr.poizon.com/product/low-top-sneakers-61043871",
        "title": "Low-top Sneakers 1",
        "rating": null,
        "review_count": null,
        "sold_count": 1900,
        "category": "Sneakers",
        "shop": null,
        "country": "KR",
        "images": [
          "https://cdn-img.poizonapp.com/a.jpg"
        ],
        "price": {
          "amount": 93340,
          "original": null,
          "currency": "KRW"
        },
        "brand": "Brand",
        "attributes": [
          {
            "name": "Style code",
            "value": "AB1234-100"
          },
          {
            "name": "Release date",
            "value": "2018-02-01"
          }
        ]
      },
      {
        "id": "61043872",
        "platform": "dewu",
        "url": "https://kr.poizon.com/product/low-top-sneakers-61043872",
        "title": "Low-top Sneakers 2",
        "rating": null,
        "review_count": null,
        "sold_count": 1900,
        "category": "Sneakers",
        "shop": null,
        "country": "KR",
        "images": [
          "https://cdn-img.poizonapp.com/a.jpg"
        ],
        "price": {
          "amount": 93340,
          "original": null,
          "currency": "KRW"
        },
        "brand": "Brand",
        "attributes": [
          {
            "name": "Style code",
            "value": "AB1234-100"
          },
          {
            "name": "Release date",
            "value": "2018-02-01"
          }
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
    "endpoint": "dewu.products.search",
    "platform": "dewu",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0159",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Dewu (POIZON) endpoints

- [Dewu (POIZON) price by size](https://feedmcp.com/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Dewu (POIZON) product price](https://feedmcp.com/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025

## Questions

### How much does the Dewu (POIZON) search endpoint cost?

$0.0159 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A Dewu product ID (SPU) is the number after spuId= in a product link; the product link or a share link works too. Product search returns international-store IDs: use those with the price-by-size endpoint, which also gives the matching SPU.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `dewu.products.search`.

---

HTML version: https://feedmcp.com/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/dewu/products/search/](https://feedmcp.com/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
