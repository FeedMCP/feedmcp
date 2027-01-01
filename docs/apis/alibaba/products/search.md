---
title: "Alibaba.com search API: $0.006 a call | FeedMCP"
description: "Search wholesale products on Alibaba.com: title, price range, quantity tiers, minimum order, units sold, certificates, and the supplier with country, years and rating, by sales, price range or supplier country, 48 a page, up to 10 pages. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/alibaba/products/search/"
---
[Data APIs](../../../apis.md) / [Alibaba.com](../../alibaba.md)


# Alibaba.com search API

Search wholesale products on Alibaba.com: title, price range, quantity tiers, minimum order, units sold, certificates, and the supplier with country, years and rating, by sales, price range or supplier country, 48 a page, up to 10 pages.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/alibaba/products/search` |
| ID | `alibaba.products.search` |
| Price | **$0.006** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Use English keywords; prices are in USD. `price.amount` is the lowest price at the largest quantity, with every step in `price_tiers`. `country` filters by where the supplier is. Filters carry over from the first page, so you can leave them out when paging.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword, in English |
| `sort` | `default` / `sales` | no | Order: default, or sales over the last 180 days; default `default` |
| `min_price` | integer | no | Lowest price (USD) |
| `max_price` | integer | no | Highest price (USD) |
| `country` | `any` / `CN` / `HK` / `TW` / `VN` / `IN` / `PK` / `BD` / `TH` / `MY` / `ID` / `KR` / `JP` / `TR` / `US` / `DE` / `IT` | no | Supplier country or region; any means no filter; default `any` |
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
| `price.max` | number | Top of the price range (Taobao, 1688, Xianyu, Dewu and AliExpress product endpoints, Alibaba.com and Shopify, when variants or quantities differ in price; amount is the lowest) |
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
| `min_order / unit` | number / string | Minimum order and its unit (1688 and Alibaba.com) |
| `price_tiers` | {min, max, price}[] | Price by quantity; a null max means and above (Alibaba.com and 1688 factory products) |
| `shop.url` | string | Link of the shop or seller |
| `shop.years` | number | Years the supplier has been on the platform (1688 search and Alibaba.com) |
| `shop.review_count` | number | Reviews or feedback the shop or seller has |
| `shop.country` | string | Country of the shop or supplier |
| `sponsored` | boolean | Sponsored placement or not (Amazon category products, AliExpress and Alibaba.com search) |
| `tags` | string[] | Promotion, service or product labels |

## When you are charged

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=alibaba.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/alibaba/products/search?keyword=yoga+mat" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/alibaba/products/search",
    params={"keyword": "yoga mat"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/alibaba/products/search?keyword=yoga+mat", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "alibaba.products.search",
  "params": {
    "keyword": "yoga mat"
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
        "id": "1601228554521",
        "platform": "alibaba",
        "url": "https://www.alibaba.com/product-detail/Yoga-Mat_1601228554521.html",
        "title": "Custom yoga mat 1",
        "rating": 4.8,
        "review_count": null,
        "sold_count": 1507,
        "category": "Yoga Mats",
        "shop": {
          "id": "trailoutfitters",
          "name": "Trail Outfitters Co., Ltd.",
          "url": "https://trailoutfitters.en.alibaba.com/",
          "years": 6,
          "rating": 4.7,
          "review_count": 20,
          "country": "CN"
        },
        "country": null,
        "images": [
          "https://s.alicdn.com/@sc04/kf/a.png"
        ],
        "price": {
          "amount": 1.2,
          "original": null,
          "currency": "USD",
          "max": 1.8
        },
        "price_tiers": [
          {
            "min": 50,
            "max": 499,
            "price": 1.8
          },
          {
            "min": 500,
            "max": null,
            "price": 1.2
          }
        ],
        "min_order": 50,
        "unit": "piece",
        "tags": [
          "Verified supplier",
          "Gold supplier",
          "CE"
        ],
        "sponsored": false
      },
      {
        "id": "1601228554522",
        "platform": "alibaba",
        "url": "https://www.alibaba.com/product-detail/Yoga-Mat_1601228554522.html",
        "title": "Custom yoga mat 2",
        "rating": 4.8,
        "review_count": null,
        "sold_count": 1507,
        "category": "Yoga Mats",
        "shop": {
          "id": "trailoutfitters",
          "name": "Trail Outfitters Co., Ltd.",
          "url": "https://trailoutfitters.en.alibaba.com/",
          "years": 6,
          "rating": 4.7,
          "review_count": 20,
          "country": "CN"
        },
        "country": null,
        "images": [
          "https://s.alicdn.com/@sc04/kf/a.png"
        ],
        "price": {
          "amount": 1.2,
          "original": null,
          "currency": "USD",
          "max": 1.8
        },
        "price_tiers": [
          {
            "min": 50,
            "max": 499,
            "price": 1.8
          },
          {
            "min": 500,
            "max": null,
            "price": 1.2
          }
        ],
        "min_order": 50,
        "unit": "piece",
        "tags": [
          "Verified supplier",
          "Gold supplier",
          "CE"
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
    "endpoint": "alibaba.products.search",
    "platform": "alibaba",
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

## Other Alibaba.com endpoints

- [Alibaba.com product](https://feedmcp.com/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Alibaba.com search endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number before .html at the end of a product link; the link itself works too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `alibaba.products.search`.

---

HTML version: https://feedmcp.com/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/alibaba/products/search/](https://feedmcp.com/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
