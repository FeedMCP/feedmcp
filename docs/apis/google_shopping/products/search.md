---
title: "Google Shopping search API: $0.003 a call | FeedMCP"
description: "Search Google Shopping by keyword and compare prices across stores: title, price, list price, store, rating, review count, delivery note, deal labels and image, in 42 countries and regions, filterable by price, 20–40 a page. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/google_shopping/products/search/"
---
[Data APIs](../../../apis.md) / [Google Shopping](../../google_shopping.md)


# Google Shopping search API

Search Google Shopping by keyword and compare prices across stores: title, price, list price, store, rating, review count, delivery note, deal labels and image, in 42 countries and regions, filterable by price, 20–40 a page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/google_shopping/products/search` |
| ID | `google_shopping.products.search` |
| Price | **$0.003** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> When several stores sell the same product, each gets its own row with the same `id` and a different `shop.name` and price. When `multi_store` is true, the `id` works for offers, reviews and price history; when it is false, only one store sells it and the `id` does not. `url` opens the product on Google, which links to the stores. Phones sold only on a monthly plan have a null `price.amount`, with the monthly price in `tags`. Matching is fuzzy, so a specific keyword works better. No results is free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
| `country` | `US` / `GB` / `CA` / `AU` / `NZ` / `IE` / `DE` / `AT` / `CH` / `FR` / `BE` / `NL` / `IT` / `ES` / `PT` / `SE` / `NO` / `DK` / `FI` / `PL` / `CZ` / `GR` / `TR` / `AE` / `SA` / `ZA` / `IN` / `JP` / `KR` / `TW` / `HK` / `SG` / `MY` / `TH` / `VN` / `PH` / `ID` / `BR` / `MX` / `AR` / `CL` / `CO` | no | Google Shopping of which country or region, default US; prices are in its currency; default `US` |
| `sort` | `default` / `price_desc` / `rating` | no | Order: default (relevance), price_desc or rating; default `default` |
| `min_price` | integer | no | Lowest price (local currency) |
| `max_price` | integer | no | Highest price (local currency) |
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
| `condition` | string \| null | Condition, as the platform words it |
| `multi_store` | boolean | True when the id works for offers, reviews and price history (Google Shopping search only) |
| `tags` | string[] | Promotion, service or product labels |
| `shipping` | {fee, from, text} | Shipping fee, origin and note; a fee of 0 is free shipping |

## When you are charged

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=google_shopping.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_shopping/products/search?keyword=wireless+earbuds" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_shopping/products/search",
    params={"keyword": "wireless earbuds"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_shopping/products/search?keyword=wireless+earbuds", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "google_shopping.products.search",
  "params": {
    "keyword": "wireless earbuds"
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
        "id": "16265857440053998700",
        "platform": "google_shopping",
        "url": "https://www.google.com/search?ibp=oshop&prds=gpcid:16265857440053998700",
        "title": "Wireless earbuds 1",
        "rating": 4.3,
        "review_count": 1600,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": null,
          "name": "Trail Outfitters"
        },
        "country": "US",
        "images": [
          "https://encrypted-tbn1.gstatic.com/shopping?q=tbn:a"
        ],
        "price": {
          "amount": 39.95,
          "original": 110,
          "currency": "USD"
        },
        "condition": null,
        "tags": [
          "63% OFF"
        ],
        "shipping": {
          "fee": 0,
          "from": null,
          "text": "Free delivery"
        },
        "multi_store": true
      },
      {
        "id": "16265857440053998701",
        "platform": "google_shopping",
        "url": "https://www.google.com/search?ibp=oshop&prds=gpcid:16265857440053998701",
        "title": "Wireless earbuds 2",
        "rating": 4.3,
        "review_count": 1600,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": null,
          "name": "Trail Outfitters"
        },
        "country": "US",
        "images": [
          "https://encrypted-tbn1.gstatic.com/shopping?q=tbn:a"
        ],
        "price": {
          "amount": 39.95,
          "original": 110,
          "currency": "USD"
        },
        "condition": null,
        "tags": [
          "63% OFF"
        ],
        "shipping": {
          "fee": 0,
          "from": null,
          "text": "Free delivery"
        },
        "multi_store": true
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "google_shopping.products.search",
    "platform": "google_shopping",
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

## Other Google Shopping endpoints

- [Google Shopping offers](https://feedmcp.com/apis/google_shopping/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Google Shopping product reviews](https://feedmcp.com/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Google Shopping price history](https://feedmcp.com/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Google Shopping search endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

Search takes a keyword, with country to pick the country; offers, reviews and price history take the id of a search result whose multi_store is true.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `google_shopping.products.search`.

---

HTML version: https://feedmcp.com/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/google_shopping/products/search/](https://feedmcp.com/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
