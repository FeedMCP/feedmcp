---
title: "eBay item API: $0.003 a call | FeedMCP"
description: "One eBay item: title, price, condition, Buy It Now or auction, stock, units sold, brand, category, item specifics, images, location, shipping, and the seller's feedback score and positive rate. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/ebay/products/get/"
---
[Data APIs](../../../apis.md) / [eBay](../../ebay.md)


# eBay item API

One eBay item: title, price, condition, Buy It Now or auction, stock, units sold, brand, category, item specifics, images, location, shipping, and the seller's feedback score and positive rate.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/ebay/products/get` |
| ID | `ebay.products.get` |
| Price | **$0.003** / call |
| Returns | One Product object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Usually 10–15 seconds; an item that no longer exists can end in a timeout, which is free. When eBay only shows "More than 10 available", `stock` is 10. Brand and units sold are null when the page does not show them.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Item ID (9–15 digits after /itm/) |
| `url` | string | <span class="nw">one of</span> | Item link |
| `country` | `US` / `GB` / `DE` / `AU` / `CA` / `FR` / `IT` / `ES` / `NL` / `AT` / `CH` / `IE` / `PL` | no | eBay country site, default US; an item link takes precedence; default `US` |

## Returned fields

`data.item` is one Product object, with the same fields on every platform:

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
| `stock` | number \| null | Total units in stock; for this variant on JD.com variants, and what the default seller has left on Amazon |
| `shop.review_count` | number | Reviews or feedback the shop or seller has |
| `shop.good_rate` | number | Positive feedback rate of the shop or seller, 0–1 (eBay, AliExpress product endpoint and Amazon offers) |
| `condition` | string \| null | Condition, as the platform words it |
| `listing_type` | string | Buy It Now or Auction |
| `attributes` | {name, value}[] | Product specs, such as {"name": "Material", "value": "Stainless steel"}; the variant name on JD.com variants |
| `shipping` | {fee, from, text} | Shipping fee, origin and note; a fee of 0 is free shipping |

## When you are charged

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=ebay.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/ebay/products/get?id=295012859955" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/ebay/products/get",
    params={"id": "295012859955"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/ebay/products/get?id=295012859955", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "ebay.products.get",
  "params": {
    "id": "295012859955"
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
    "item": {
      "id": "295012859955",
      "platform": "ebay",
      "url": "https://www.ebay.com/itm/295012859955",
      "title": "Insulated Water Bottle 24oz",
      "rating": null,
      "review_count": null,
      "sold_count": 3115,
      "category": "Water Bottles",
      "shop": {
        "id": null,
        "name": "trailoutfitters",
        "review_count": 1075,
        "good_rate": 0.998
      },
      "country": "US",
      "images": [
        "https://i.ebayimg.com/images/g/a/s-l1600.jpg"
      ],
      "price": {
        "amount": 17.99,
        "original": null,
        "currency": "USD"
      },
      "condition": "New",
      "listing_type": "Buy It Now",
      "stock": 10,
      "brand": "Trail Outfitters",
      "attributes": [
        {
          "name": "Material",
          "value": "Stainless Steel"
        }
      ],
      "shipping": {
        "fee": 5,
        "from": "Denver, Colorado, United States",
        "text": null
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "ebay.products.get",
    "platform": "ebay",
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

## Other eBay endpoints

- [eBay search](https://feedmcp.com/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [eBay sold listings](https://feedmcp.com/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the eBay item endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

An item ID is the number after /itm/ in an item link; the link itself works too, and sets the country site.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `ebay.products.get`.

---

HTML version: https://feedmcp.com/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/ebay/products/get/](https://feedmcp.com/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
