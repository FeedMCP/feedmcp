---
title: "1688 factory search API: $0.025 a call | FeedMCP"
description: "Find source factories on 1688 by product: name, city, main products, floor area, staff, years on 1688, repurchase, response and fulfilment rates, audits and certificates, rankings and a few of their products, about 20 a page, page by page. $0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/alibaba1688/factories/search/"
---
[Data APIs](../../../apis.md) / [1688](../../alibaba1688.md)


# 1688 factory search API

Find source factories on 1688 by product: name, city, main products, floor area, staff, years on 1688, repurchase, response and fulfilment rates, audits and certificates, rankings and a few of their products, about 20 a page, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/alibaba1688/factories/search` |
| ID | `alibaba1688.factories.search` |
| Price | **$0.025** / call |
| Returns | A page of Shop objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> About 20 a page; the first few can be sponsored, marked `sponsored`. The default order stays closest to your keyword; the other orders can mix in loosely related factories. The `id` works for the factory profile (address, equipment, lines, business registration) and the shop’s products. Anything the seller left out is null or an empty list. The order carries over from the first page when paging. Usually 7–10 seconds.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Product or factory words, in Chinese, up to 60 characters |
| `sort` | `default` / `response_rate` / `fulfillment_rate` / `interested_buyers` | no | Order: default, response_rate, fulfillment_rate or interested_buyers (most interested buyers first); default `default` |
| `cursor` | string | no | Pagination cursor. Leave it out for the first page; pass page.next_cursor for the next. Each page is billed on its own |

## Returned fields

`data.items` is a list of Shop objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Seller member ID; pass it to the shop's product list and the factory profile |
| `platform` | string | Platform: alibaba1688 |
| `url` | string \| null | Shop link |
| `name` | string \| null | Shop name |
| `rating` | number \| null | Service rating out of 5 |
| `followers` | number \| null | Followers (shop endpoint only) |
| `years` | number \| null | Years on the platform |
| `badges` | string[] | Platform badges, in Chinese, such as 超级工厂 (super factory), 实力商家 (strength merchant), 源头旗舰 (source flagship) and 金牌制造 (gold manufacturer) |
| `location` | string \| null | City |
| `main_products` | string[] | Main products |
| `employees` | string \| null | Staff, such as 101~200人 |
| `factory_area_m2` | number \| null | Floor area in square metres |
| `audits` | string[] | Third-party audits, such as sgs or tuv |
| `repurchase_rate / response_rate / fulfillment_rate` | number \| null | Repurchase, response and fulfilment rates, 0–1 |
| `rankings` | {name, rank}[] | Rankings it is on, with position |
| `rank` | number \| null | Position in the search results; null for sponsored rows |
| `sponsored` | boolean \| null | Sponsored placement or not |
| `interested_buyers` | number \| null | Interested buyers |
| `tags` | string[] | Certificate and service labels, in Chinese |
| `products` | {id, title, url, image}[] | A few of its products; pass `id` to the product endpoint |

## When you are charged

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=alibaba1688.factories.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/alibaba1688/factories/search?keyword=%E9%9C%B2%E8%90%A5%E6%8E%A8%E8%BD%A6" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/alibaba1688/factories/search",
    params={"keyword": "露营推车"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/alibaba1688/factories/search?keyword=%E9%9C%B2%E8%90%A5%E6%8E%A8%E8%BD%A6", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "alibaba1688.factories.search",
  "params": {
    "keyword": "露营推车"
  },
  "max_price": "0.025"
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
        "id": "b2b-100000000001",
        "platform": "alibaba1688",
        "url": "https://winport.m.1688.com/page/index.html?memberId=b2b-100000000001",
        "name": "某某户外用品厂 1",
        "rating": null,
        "followers": null,
        "years": 11,
        "badges": [
          "超级工厂",
          "实力商家",
          "金牌制造 1钻"
        ],
        "location": "金华",
        "main_products": [
          "露营推车",
          "折叠桌椅"
        ],
        "employees": "95",
        "factory_area_m2": 8500,
        "audits": [
          "sgs"
        ],
        "repurchase_rate": 0.54,
        "response_rate": 0.84,
        "fulfillment_rate": 1,
        "rankings": [
          {
            "name": "露营推车热度榜",
            "rank": 8
          }
        ],
        "rank": 1,
        "tags": [
          "ISO 9001认证",
          "可开专票"
        ],
        "sponsored": false,
        "interested_buyers": 281,
        "products": [
          {
            "id": "959221105722",
            "title": "露营推车 可折叠",
            "url": "https://detail.1688.com/offer/959221105722.html",
            "image": "https://cbu01.alicdn.com/img/ibank/a.jpg"
          }
        ]
      },
      {
        "id": "b2b-100000000002",
        "platform": "alibaba1688",
        "url": "https://winport.m.1688.com/page/index.html?memberId=b2b-100000000002",
        "name": "某某户外用品厂 2",
        "rating": null,
        "followers": null,
        "years": 11,
        "badges": [
          "超级工厂",
          "实力商家",
          "金牌制造 1钻"
        ],
        "location": "金华",
        "main_products": [
          "露营推车",
          "折叠桌椅"
        ],
        "employees": "95",
        "factory_area_m2": 8500,
        "audits": [
          "sgs"
        ],
        "repurchase_rate": 0.54,
        "response_rate": 0.84,
        "fulfillment_rate": 1,
        "rankings": [
          {
            "name": "露营推车热度榜",
            "rank": 8
          }
        ],
        "rank": 2,
        "tags": [
          "ISO 9001认证",
          "可开专票"
        ],
        "sponsored": false,
        "interested_buyers": 281,
        "products": [
          {
            "id": "959221105722",
            "title": "露营推车 可折叠",
            "url": "https://detail.1688.com/offer/959221105722.html",
            "image": "https://cbu01.alicdn.com/img/ibank/a.jpg"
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
    "endpoint": "alibaba1688.factories.search",
    "platform": "alibaba1688",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.025",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other 1688 endpoints

- [1688 product search](https://feedmcp.com/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [1688 product](https://feedmcp.com/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [1688 product reviews](https://feedmcp.com/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [1688 image search](https://feedmcp.com/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [1688 shop](https://feedmcp.com/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [1688 shop products](https://feedmcp.com/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [1688 factory products](https://feedmcp.com/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0079
- [1688 factory profile](https://feedmcp.com/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the 1688 factory search endpoint cost?

$0.025 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after /offer/ in a product link; the link itself works too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `alibaba1688.factories.search`.

---

HTML version: https://feedmcp.com/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/alibaba1688/factories/search/](https://feedmcp.com/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
