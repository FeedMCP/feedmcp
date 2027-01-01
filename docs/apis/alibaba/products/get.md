---
title: "Alibaba.com product API: $0.003 a call | FeedMCP"
description: "One Alibaba.com product: title, description, price range, quantity tiers, minimum order, units sold, variants, specs, certificates, images, video and ships-from country, plus the supplier's years, rating, review count and on-time delivery rate. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/alibaba/products/get/"
---
[Data APIs](../../../apis.md) / [Alibaba.com](../../alibaba.md)


# Alibaba.com product API

One Alibaba.com product: title, description, price range, quantity tiers, minimum order, units sold, variants, specs, certificates, images, video and ships-from country, plus the supplier's years, rating, review count and on-time delivery rate.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/alibaba/products/get` |
| ID | `alibaba.products.get` |
| Price | **$0.003** / call |
| Returns | One Product object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Alibaba.com mostly prices by quantity, not by variant; then use `price_tiers` and `options`, and `variants` is empty. `tags` lists supplier badges and product certificates. Contact details are not returned.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Product ID (the number before .html in the link) |
| `url` | string | <span class="nw">one of</span> | Product link (alibaba.com/product-detail/…) |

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
| `stock` | number \| null | Total units in stock; for this variant on JD.com variants, and what the default seller has left on Amazon |
| `min_order / unit` | number / string | Minimum order and its unit (1688 and Alibaba.com) |
| `price_tiers` | {min, max, price}[] | Price by quantity; a null max means and above (Alibaba.com and 1688 factory products) |
| `shop.url` | string | Link of the shop or seller |
| `shop.years` | number | Years the supplier has been on the platform (1688 search and Alibaba.com) |
| `shop.review_count` | number | Reviews or feedback the shop or seller has |
| `shop.country` | string | Country of the shop or supplier |
| `shop.on_time_rate` | number | Supplier's on-time delivery rate, 0–1 (Alibaba.com product endpoint only) |
| `posted_at` | string \| null | When it was listed |
| `tags` | string[] | Promotion, service or product labels |
| `options` | {name, values}[] | Variant options (Douyin, Dewu, Etsy, Shopee and Alibaba.com, without a price for each) |
| `attributes` | {name, value}[] | Product specs, such as {"name": "Material", "value": "Stainless steel"}; the variant name on JD.com variants |
| `detail_images` | string[] | Pictures in the product description |
| `videos` | string[] | Product videos (Temu, Shopee, AliExpress and Alibaba.com product endpoints) |
| `shipping` | {fee, from, text} | Shipping fee, origin and note; a fee of 0 is free shipping |

## When you are charged

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=alibaba.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/alibaba/products/get?id=1601228554529" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/alibaba/products/get",
    params={"id": "1601228554529"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/alibaba/products/get?id=1601228554529", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "alibaba.products.get",
  "params": {
    "id": "1601228554529"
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
      "id": "1601228554529",
      "platform": "alibaba",
      "url": "https://www.alibaba.com/product-detail/Yoga-Mat_1601228554529.html",
      "title": "Custom yoga mat",
      "rating": 4.8,
      "review_count": 12,
      "sold_count": 1507,
      "category": "Yoga Mats",
      "shop": {
        "id": "trailoutfitters",
        "name": "Trail Outfitters Co., Ltd.",
        "url": "https://trailoutfitters.en.alibaba.com/",
        "years": 6,
        "rating": 4.4,
        "review_count": 144,
        "country": "CN",
        "on_time_rate": 0.922
      },
      "country": null,
      "images": [
        "https://sc04.alicdn.com/kf/a.png"
      ],
      "description": "Non-slip TPE yoga mat, custom logo accepted.",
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
      "stock": null,
      "options": [
        {
          "name": "Color",
          "values": [
            "Black",
            "Blue"
          ]
        }
      ],
      "variants": [],
      "attributes": [
        {
          "name": "Material",
          "value": "TPE"
        }
      ],
      "detail_images": [
        "https://sc04.alicdn.com/kf/b.png"
      ],
      "videos": [
        "https://gv.videocdn.alibaba.com/a.mp4"
      ],
      "posted_at": "2026-08-13T00:00:00.000Z",
      "tags": [
        "Verified supplier",
        "Gold supplier",
        "CE"
      ],
      "shipping": {
        "fee": null,
        "from": "CN",
        "text": "FOB"
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "alibaba.products.get",
    "platform": "alibaba",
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

## Other Alibaba.com endpoints

- [Alibaba.com search](https://feedmcp.com/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the Alibaba.com product endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number before .html at the end of a product link; the link itself works too.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `alibaba.products.get`.

---

HTML version: https://feedmcp.com/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/alibaba/products/get/](https://feedmcp.com/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
