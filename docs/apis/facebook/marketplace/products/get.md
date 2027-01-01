---
title: "Facebook Marketplace listing API: $0.003 a call | FeedMCP"
description: "One Facebook Marketplace listing: title, description, price, condition, city, posting time, sold or not, delivery options, attributes, images and the seller's rating. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/facebook/marketplace/products/get/"
---
[Data APIs](../../../../apis.md) / [Facebook](../../../facebook.md)


# Facebook Marketplace listing API

One Facebook Marketplace listing: title, description, price, condition, city, posting time, sold or not, delivery options, attributes, images and the seller's rating.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/facebook/marketplace/products/get` |
| ID | `facebook.marketplace.products.get` |
| Price | **$0.003** / call |
| Returns | One Product object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Sellers are mostly private people, so their names and accounts are not returned, only the rating. `shipping.text` lists the delivery options, such as in person.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Listing ID (the number after /marketplace/item/) |
| `url` | string | <span class="nw">one of</span> | Listing link (facebook.com/marketplace/item/…) |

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
| `shop.review_count` | number | Reviews or feedback the shop or seller has |
| `condition` | string \| null | Condition, as the platform words it |
| `sold` | boolean \| null | Already sold or not |
| `location` | string \| null | Where the item is |
| `posted_at` | string \| null | When it was listed |
| `attributes` | {name, value}[] | Product specs, such as {"name": "Material", "value": "Stainless steel"}; the variant name on JD.com variants |
| `shipping` | {fee, from, text} | Shipping fee, origin and note; a fee of 0 is free shipping |

## When you are charged

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=facebook.marketplace.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/facebook/marketplace/products/get?id=1684155636540332" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/facebook/marketplace/products/get",
    params={"id": "1684155636540332"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/facebook/marketplace/products/get?id=1684155636540332", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "facebook.marketplace.products.get",
  "params": {
    "id": "1684155636540332"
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
      "id": "1684155636540332",
      "platform": "facebook",
      "url": "https://www.facebook.com/marketplace/item/1684155636540332/",
      "title": "Mountain bike",
      "rating": null,
      "review_count": null,
      "sold_count": null,
      "category": null,
      "shop": {
        "id": null,
        "name": null,
        "rating": 4.6,
        "review_count": 70
      },
      "country": null,
      "images": [
        "https://scontent.xx.fbcdn.net/a.jpg"
      ],
      "price": {
        "amount": 30,
        "original": null,
        "currency": "USD"
      },
      "description": "Good shape, new tires.",
      "condition": "Used - Good",
      "location": "New Hyde Park, NY",
      "posted_at": "2026-12-23T18:02:55.000Z",
      "sold": false,
      "attributes": [
        {
          "name": "Condition",
          "value": "Used - Good"
        }
      ],
      "shipping": {
        "fee": null,
        "from": "New Hyde Park, NY",
        "text": "in person"
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "facebook.marketplace.products.get",
    "platform": "facebook",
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

## Other Facebook endpoints

- [Facebook page](https://feedmcp.com/apis/facebook/pages/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Facebook page posts](https://feedmcp.com/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Facebook post](https://feedmcp.com/apis/facebook/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Facebook post comments](https://feedmcp.com/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Facebook video transcript](https://feedmcp.com/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Facebook Marketplace search](https://feedmcp.com/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the Facebook Marketplace listing endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A public page is the name or number after facebook.com/, or the page link; a post takes its link.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `facebook.marketplace.products.get`.

---

HTML version: https://feedmcp.com/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/facebook/marketplace/products/get/](https://feedmcp.com/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
