---
title: "1688 factory profile API: $0.006 a call | FeedMCP"
description: "One 1688 factory: address, founding date, staff, floor area, production lines and equipment, yearly sales, processing modes, minimum order, certificates and audits, repurchase, response and fulfilment rates, rankings and business registration. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/alibaba1688/factories/get/"
---
[Data APIs](../../../apis.md) / [1688](../../alibaba1688.md)


# 1688 factory profile API

One 1688 factory: address, founding date, staff, floor area, production lines and equipment, yearly sales, processing modes, minimum order, certificates and audits, repurchase, response and fulfilment rates, rankings and business registration.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/alibaba1688/factories/get` |
| ID | `alibaba1688.factories.get` |
| Price | **$0.006** / call |
| Returns | One Shop object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Only sellers with a factory profile on 1688 have one. Staff, equipment and lines are filled in by the seller; missing ones are null or an empty list.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Seller member ID (id from the 1688 shop endpoint, usually starts with b2b-) |
| `url` | string | <span class="nw">one of</span> | Shop link that contains memberId= |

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
| `description` | string \| null | About the factory |
| `location` | string \| null | City |
| `address` | string \| null | Full address |
| `established_at` | string \| null | Founding date |
| `main_products` | string[] | Main products |
| `employees` | string \| null | Staff, such as 101~200人 |
| `factory_area_m2` | number \| null | Floor area in square metres |
| `production_lines` | number \| null | Production lines |
| `equipment` | {name, model, brand, count}[] | Equipment |
| `processing_modes` | string[] | Processing modes, such as to drawing or to sample |
| `min_order` | string \| null | Minimum order |
| `annual_sales / monthly_output` | string \| null | Yearly sales and monthly output |
| `own_brands / patent_count` | string[] / number | Own brands and patents |
| `certifications` | string[] | Certificates |
| `audits` | string[] | Third-party audits, such as sgs or tuv |
| `vat_invoice` | boolean \| null | Issues VAT invoices or not |
| `repurchase_rate / response_rate / fulfillment_rate` | number \| null | Repurchase, response and fulfilment rates, 0–1 |
| `rankings` | {name, rank}[] | Rankings it is on, with position |
| `company` | object \| null | Business registration: name, credit_code, registered_capital, type, established_at, address and business_scope |
| `images / videos` | string[] | Factory photos and videos |

## When you are charged

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=alibaba1688.factories.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/alibaba1688/factories/get?id=b2b-221305055870519f50" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/alibaba1688/factories/get",
    params={"id": "b2b-221305055870519f50"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/alibaba1688/factories/get?id=b2b-221305055870519f50", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "alibaba1688.factories.get",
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
      "followers": null,
      "years": 5,
      "badges": [
        "实力商家",
        "源头旗舰"
      ],
      "description": "专注户外保温杯，自主研发、生产和销售。",
      "location": "金华市",
      "address": "浙江省金华市某某工业区 1 号楼",
      "established_at": "2021-02-04",
      "main_products": [
        "保温杯",
        "运动水壶"
      ],
      "employees": "101~200人",
      "factory_area_m2": 3500,
      "production_lines": 6,
      "equipment": [
        {
          "name": "注塑机",
          "model": "MA1600",
          "brand": "某某",
          "count": 6
        }
      ],
      "processing_modes": [
        "来图加工",
        "来样加工"
      ],
      "min_order": "1000套",
      "annual_sales": "2000万以上",
      "monthly_output": "500万以上",
      "own_brands": [
        "小林户外"
      ],
      "patent_count": 6,
      "certifications": [
        "ISO 9001"
      ],
      "audits": [
        "sgs"
      ],
      "vat_invoice": true,
      "repurchase_rate": 0.44,
      "response_rate": 0.98,
      "fulfillment_rate": 1,
      "rankings": [
        {
          "name": "保温杯实力榜",
          "rank": 2
        }
      ],
      "company": {
        "name": "某某户外用品有限公司",
        "credit_code": "91330700MA00000000",
        "registered_capital": "200万元",
        "type": "有限责任公司",
        "established_at": "2021-02-04",
        "address": "浙江省金华市某某工业区 1 号",
        "business_scope": "户外用品的设计、生产和销售"
      },
      "images": [
        "https://cbu01.alicdn.com/img/f.jpg"
      ],
      "videos": []
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "alibaba1688.factories.get",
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
- [1688 shop](https://feedmcp.com/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [1688 shop products](https://feedmcp.com/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [1688 factory search](https://feedmcp.com/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [1688 factory products](https://feedmcp.com/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0079

## Questions

### How much does the 1688 factory profile endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A product ID is the number after /offer/ in a product link; the link itself works too.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `alibaba1688.factories.get`.

---

HTML version: https://feedmcp.com/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/alibaba1688/factories/get/](https://feedmcp.com/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
