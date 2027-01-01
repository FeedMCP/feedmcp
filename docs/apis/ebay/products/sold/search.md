---
title: "eBay sold listings API: $0.006 a call | FeedMCP"
description: "What recently sold on eBay for a keyword: sold price, shipping, sale date, condition, seller and image, on 13 country sites, looking back as many days as you set, 20 a page, page by page. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/ebay/products/sold/search/"
---
[Data APIs](../../../../apis.md) / [eBay](../../../ebay.md)


# eBay sold listings API

What recently sold on eBay for a keyword: sold price, shipping, sale date, condition, seller and image, on 13 country sites, looking back as many days as you set, 20 a page, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/ebay/products/sold/search` |
| ID | `ebay.products.sold.search` |
| Price | **$0.006** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 20 a page, latest sales first. `price.amount` is the sold price eBay shows, without shipping; when a best offer was accepted it can be the price before the offer. `sold_at` is accurate to the day.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
| `country` | `US` / `GB` / `DE` / `AU` / `CA` / `FR` / `IT` / `ES` / `NL` / `AT` / `CH` / `IE` / `PL` | no | eBay country site, default US; default `US` |
| `days` | integer | no | How many days back, default 30, at most 90; default `30` |
| `min_price` | integer | no | Lowest sold price (the site's currency) |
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
| `shop.review_count` | number | Reviews or feedback the shop or seller has |
| `shop.good_rate` | number | Positive feedback rate of the shop or seller, 0–1 (eBay, AliExpress product endpoint and Amazon offers) |
| `condition` | string \| null | Condition, as the platform words it |
| `listing_type` | string | Buy It Now or Auction |
| `sold_at` | string \| null | Date it sold |
| `shipping` | {fee, from, text} | Shipping fee, origin and note; a fee of 0 is free shipping |

## When you are charged

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=ebay.products.sold.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/ebay/products/sold/search?keyword=pokemon+cards" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/ebay/products/sold/search",
    params={"keyword": "pokemon cards"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/ebay/products/sold/search?keyword=pokemon+cards", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "ebay.products.sold.search",
  "params": {
    "keyword": "pokemon cards"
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
        "id": "318739239571",
        "platform": "ebay",
        "url": "https://www.ebay.com/itm/318739239571",
        "title": "Trading card 1",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": null,
          "name": "trailoutfitters",
          "review_count": 2300,
          "good_rate": 0.999
        },
        "country": "US",
        "images": [
          "https://i.ebayimg.com/images/g/a/s-l1600.jpg"
        ],
        "price": {
          "amount": 2.99,
          "original": null,
          "currency": "USD"
        },
        "condition": "Pre-Owned",
        "sold_at": "2026-12-30T00:00:00.000Z",
        "listing_type": "Auction",
        "shipping": {
          "fee": 1.5,
          "from": null,
          "text": null
        }
      },
      {
        "id": "318739239572",
        "platform": "ebay",
        "url": "https://www.ebay.com/itm/318739239572",
        "title": "Trading card 2",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": null,
          "name": "trailoutfitters",
          "review_count": 2300,
          "good_rate": 0.999
        },
        "country": "US",
        "images": [
          "https://i.ebayimg.com/images/g/a/s-l1600.jpg"
        ],
        "price": {
          "amount": 2.99,
          "original": null,
          "currency": "USD"
        },
        "condition": "Pre-Owned",
        "sold_at": "2026-12-30T00:00:00.000Z",
        "listing_type": "Auction",
        "shipping": {
          "fee": 1.5,
          "from": null,
          "text": null
        }
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "ebay.products.sold.search",
    "platform": "ebay",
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

## Other eBay endpoints

- [eBay search](https://feedmcp.com/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [eBay item](https://feedmcp.com/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the eBay sold listings endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

An item ID is the number after /itm/ in an item link; the link itself works too, and sets the country site.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `ebay.products.sold.search`.

---

HTML version: https://feedmcp.com/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/ebay/products/sold/search/](https://feedmcp.com/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
