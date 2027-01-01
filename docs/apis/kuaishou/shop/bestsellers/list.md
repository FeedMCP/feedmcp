---
title: "Kuaishou Shop best sellers API: $0.003 a call | FeedMCP"
description: "The products selling best on Kuaishou right now, the whole list in one call (up to 50): rank, title, price, popularity, positive review rate, shop ID and image. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/kuaishou/shop/bestsellers/list/"
---
[Data APIs](../../../../apis.md) / [Kuaishou](../../../kuaishou.md)


# Kuaishou Shop best sellers API

The products selling best on Kuaishou right now, the whole list in one call (up to 50): rank, title, price, popularity, positive review rate, shop ID and image.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/kuaishou/shop/bestsellers/list` |
| ID | `kuaishou.shop.bestsellers.list` |
| Price | **$0.003** / call |
| Returns | A page of Product objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> The whole list in one call, with no further pages. It changes all the time; ranks are for this moment. `heat` is the popularity figure Kuaishou shows, not units sold. The list has no units sold, rating or shop name, so those are null. `shop.id` is the seller’s Kuaishou account ID, which works for the account and video-list endpoints.

## Parameters

No parameters.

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
| `good_rate` | number \| null | Positive-review rate, 0–1 (JD.com search and product endpoints, Douyin product search and Kuaishou best sellers) |
| `heat` | number \| null | Popularity figure shown by Kuaishou, such as 816000 (Kuaishou best sellers only) |
| `rank` | number | Position on the list, counted on across pages |
| `tags` | string[] | Promotion, service or product labels |

## When you are charged

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=kuaishou.shop.bestsellers.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/kuaishou/shop/bestsellers/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/kuaishou/shop/bestsellers/list",
    params={},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/kuaishou/shop/bestsellers/list", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "kuaishou.shop.bestsellers.list",
  "params": {},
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
        "id": "3853620558031",
        "platform": "kuaishou",
        "url": "https://app.kwaixiaodian.com/merchant/shop/detail?id=3853620558031",
        "title": "大容量保温杯 1L 1",
        "images": [
          "https://p66-plat.ndcjl.com/bs2/image-kwaishop-product/a.jpg"
        ],
        "price": {
          "amount": 39.9,
          "original": null,
          "currency": "CNY"
        },
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "1000000001",
          "name": null
        },
        "country": "CN",
        "rank": 1,
        "heat": 815000,
        "good_rate": 0.98,
        "tags": []
      },
      {
        "id": "3853620558032",
        "platform": "kuaishou",
        "url": "https://app.kwaixiaodian.com/merchant/shop/detail?id=3853620558032",
        "title": "大容量保温杯 1L 2",
        "images": [
          "https://p66-plat.ndcjl.com/bs2/image-kwaishop-product/a.jpg"
        ],
        "price": {
          "amount": 39.9,
          "original": null,
          "currency": "CNY"
        },
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "1000000001",
          "name": null
        },
        "country": "CN",
        "rank": 2,
        "heat": 814000,
        "good_rate": 0.98,
        "tags": []
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "kuaishou.shop.bestsellers.list",
    "platform": "kuaishou",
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

## Other Kuaishou endpoints

- [Kuaishou video search](https://feedmcp.com/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [Kuaishou video](https://feedmcp.com/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Kuaishou video comments](https://feedmcp.com/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Kuaishou profile](https://feedmcp.com/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [Kuaishou account videos](https://feedmcp.com/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [Kuaishou trending](https://feedmcp.com/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Kuaishou comment replies](https://feedmcp.com/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Kuaishou account search](https://feedmcp.com/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03

## Questions

### How much does the Kuaishou Shop best sellers endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A video ID is the 3x… code after photoId= in a share link; an account is the numeric user ID (author.id in a video).

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `kuaishou.shop.bestsellers.list`.

## Related answers & guides

- [MediaCrawler keeps breaking or requiring login—what is a reliable API alternative?](https://feedmcp.com/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/kuaishou/shop/bestsellers/list/](https://feedmcp.com/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
