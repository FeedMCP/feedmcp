---
title: "1688 shop API: $0.006 a call | FeedMCP"
description: "One 1688 shop: name, service rating, followers, years on the platform, supplier badges, buyers' impression tags and basic facts; the link of any product it sells works too. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/alibaba1688/shops/get/"
---
[Data APIs](../../../apis.md) / [1688](../../alibaba1688.md)


# 1688 shop API

One 1688 shop: name, service rating, followers, years on the platform, supplier badges, buyers' impression tags and basic facts; the link of any product it sells works too.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/alibaba1688/shops/get` |
| ID | `alibaba1688.shops.get` |
| Price | **$0.006** / call |
| Returns | One Shop object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Without a member ID, pass the link of any product the shop sells; that is slower (10–25 seconds), so set a 60-second timeout. The `id` it returns works for the shop's products and the factory profile.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Seller member ID (usually starts with b2b-), or the ID of one of the shop's products |
| `url` | string | <span class="nw">one of</span> | Shop link that contains memberId=, or the link of one of the shop's products |

## Returned fields

`data.item` is one Shop object, with the same fields on every platform:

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
| `impressions` | {name, count}[] | Buyers' impression tags and how often each came up |
| `attributes` | {name, value}[] | Basic facts, such as founding year and floor area |

## When you are charged

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=alibaba1688.shops.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/alibaba1688/shops/get?id=b2b-221305055870519f50" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/alibaba1688/shops/get",
    params={"id": "b2b-221305055870519f50"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/alibaba1688/shops/get?id=b2b-221305055870519f50", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "alibaba1688.shops.get",
  "params": {
    "id": "b2b-221305055870519f50"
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
    "item": {
      "id": "b2b-221305055870519f50",
      "platform": "alibaba1688",
      "url": "https://winport.m.1688.com/page/index.html?memberId=b2b-221305055870519f50",
      "name": "某某户外用品厂",
      "rating": 4,
      "followers": 11124,
      "years": 5,
      "badges": [
        "实力商家",
        "源头旗舰"
      ],
      "impressions": [
        {
          "name": "质量不错",
          "count": 206
        },
        {
          "name": "发货快",
          "count": 155
        }
      ],
      "attributes": [
        {
          "name": "成立时间",
          "value": "2021年"
        },
        {
          "name": "企业面积",
          "value": "3500m²"
        }
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "alibaba1688.shops.get",
    "platform": "alibaba1688",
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

## Other 1688 endpoints

- [1688 product search](https://feedmcp.com/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [1688 product](https://feedmcp.com/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [1688 product reviews](https://feedmcp.com/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [1688 image search](https://feedmcp.com/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [1688 shop products](https://feedmcp.com/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [1688 factory search](https://feedmcp.com/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [1688 factory products](https://feedmcp.com/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0079
- [1688 factory profile](https://feedmcp.com/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the 1688 shop endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after /offer/ in a product link; the link itself works too.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `alibaba1688.shops.get`.

---

HTML version: https://feedmcp.com/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/alibaba1688/shops/get/](https://feedmcp.com/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
