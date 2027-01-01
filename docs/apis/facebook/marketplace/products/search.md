---
title: "Facebook Marketplace search API: $0.006 a call | FeedMCP"
description: "Search Facebook Marketplace listings by keyword and city: title, price, city, posting time and image, 20 a page, page by page. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/facebook/marketplace/products/search/"
---
[Data APIs](../../../../apis.md) / [Facebook](../../../facebook.md)


# Facebook Marketplace search API

Search Facebook Marketplace listings by keyword and city: title, price, city, posting time and image, 20 a page, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/facebook/marketplace/products/search` |
| ID | `facebook.marketplace.products.search` |
| Price | **$0.006** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 20 a page. A `price.amount` of 0 means free. Use the city part of a Marketplace link (such as nyc, la or chicago); for a city it does not know, Facebook answers for another place, so check `location`.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
| `location` | string | no | City: the part after facebook.com/marketplace/ in a Marketplace link, such as nyc, la, chicago or london; default nyc; default `nyc` |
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
| `location` | string \| null | Where the item is |
| `posted_at` | string \| null | When it was listed |

## When you are charged

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=facebook.marketplace.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/facebook/marketplace/products/search?keyword=bicycle" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/facebook/marketplace/products/search",
    params={"keyword": "bicycle"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/facebook/marketplace/products/search?keyword=bicycle", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "facebook.marketplace.products.search",
  "params": {
    "keyword": "bicycle"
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
        "id": "991815663809511",
        "platform": "facebook",
        "url": "https://www.facebook.com/marketplace/item/991815663809511/",
        "title": "Mountain bike 1",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": null,
        "country": null,
        "images": [
          "https://scontent.xx.fbcdn.net/a.jpg"
        ],
        "price": {
          "amount": 25,
          "original": null,
          "currency": "USD"
        },
        "condition": null,
        "location": "Newark, NJ",
        "posted_at": "2026-12-25T00:08:25.000Z"
      },
      {
        "id": "991815663809512",
        "platform": "facebook",
        "url": "https://www.facebook.com/marketplace/item/991815663809512/",
        "title": "Mountain bike 2",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": null,
        "country": null,
        "images": [
          "https://scontent.xx.fbcdn.net/a.jpg"
        ],
        "price": {
          "amount": 25,
          "original": null,
          "currency": "USD"
        },
        "condition": null,
        "location": "Newark, NJ",
        "posted_at": "2026-12-25T00:08:25.000Z"
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "facebook.marketplace.products.search",
    "platform": "facebook",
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

## Other Facebook endpoints

- [Facebook page](https://feedmcp.com/apis/facebook/pages/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Facebook page posts](https://feedmcp.com/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Facebook post](https://feedmcp.com/apis/facebook/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Facebook post comments](https://feedmcp.com/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Facebook video transcript](https://feedmcp.com/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Facebook Marketplace listing](https://feedmcp.com/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Facebook Marketplace search endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A public page is the name or number after facebook.com/, or the page link; a post takes its link.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `facebook.marketplace.products.search`.

---

HTML version: https://feedmcp.com/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/facebook/marketplace/products/search/](https://feedmcp.com/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
