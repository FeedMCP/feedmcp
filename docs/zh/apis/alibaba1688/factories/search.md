---
title: "1688 工厂搜索 API：每次 $0.025 | FeedMCP"
description: "按产品词找 1688 的源头工厂：店名、所在地、主营产品、厂房面积、员工人数、开店年数、回头率、响应率、履约率、验厂和认证、榜单名次，以及几个代表商品，每页约 20 家，可往后翻页。 成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/alibaba1688/factories/search/"
---
[数据接口](../../../apis.md) / [1688](../../alibaba1688.md)


# 1688 工厂搜索 API

按产品词找 1688 的源头工厂：店名、所在地、主营产品、厂房面积、员工人数、开店年数、回头率、响应率、履约率、验厂和认证、榜单名次，以及几个代表商品，每页约 20 家，可往后翻页。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/alibaba1688/factories/search` |
| ID | `alibaba1688.factories.search` |
| 价格 | **$0.025** / 次 |
| 返回 | 一页 店铺对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 每页约 20 家，最前面几家可能是广告位，`sponsored` 为 true。默认排序最贴近关键词，按响应率、履约率或意向客户排序时可能混进关系不大的工厂。`id` 可以接着查工厂档案（地址、设备、产线、工商登记）和店铺商品。商家没填的为 null 或空列表。翻页时不用再传排序，会沿用第一页的。一般 7–10 秒。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 要找的产品或工厂词，用中文，最多 60 个字 |
| `sort` | `default` / `response_rate` / `fulfillment_rate` / `interested_buyers` | 否 | 排序：default 综合、response_rate 响应率最高、fulfillment_rate 履约率最高、interested_buyers 意向客户最多，默认 `default` |
| `cursor` | string | 否 | 翻页游标。第一页不传；下一页传上一页返回的 page.next_cursor。每一页单独计费 |

## 返回字段

`data.items` 是一组「店铺」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 卖家会员编号，可以直接传给店铺商品和工厂档案接口 |
| `platform` | string | 平台：alibaba1688 |
| `url` | string \| null | 店铺链接 |
| `name` | string \| null | 店铺名 |
| `rating` | number \| null | 服务评分，满分 5 |
| `followers` | number \| null | 粉丝数（只有店铺资料） |
| `years` | number \| null | 开店年数 |
| `badges` | string[] | 平台给的标识，例如超级工厂、实力商家、源头旗舰、金牌制造 |
| `location` | string \| null | 所在城市 |
| `main_products` | string[] | 主营产品 |
| `employees` | string \| null | 员工人数，例如 101~200人 |
| `factory_area_m2` | number \| null | 厂房面积（平方米） |
| `audits` | string[] | 第三方验厂，例如 sgs、tuv |
| `repurchase_rate / response_rate / fulfillment_rate` | number \| null | 回头率、响应率、履约率，0–1 |
| `rankings` | {name, rank}[] | 上了哪些榜、第几名 |
| `rank` | number \| null | 在搜索结果里的名次；广告位是 null |
| `sponsored` | boolean \| null | 是不是广告位 |
| `interested_buyers` | number \| null | 意向客户数 |
| `tags` | string[] | 认证和服务标签，例如 ISO 9001认证、可开专票 |
| `products` | {id, title, url, image}[] | 几个代表商品，`id` 可以传给商品详情 |

## 什么时候扣费

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=alibaba1688.factories.search&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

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

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "alibaba1688.factories.search",
  "params": {
    "keyword": "露营推车"
  },
  "max_price": "0.025"
}
```

## 返回示例

示例数据是虚构的，格式和真实返回一致。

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

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## 1688的其他接口

- [1688 商品搜索](https://feedmcp.com/zh/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.01
- [1688 商品详情](https://feedmcp.com/zh/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.01
- [1688 商品评价](https://feedmcp.com/zh/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 以图搜货](https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 店铺资料](https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [1688 店铺的商品](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 工厂的商品](https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0079
- [1688 工厂档案](https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### 1688 工厂搜索接口多少钱？

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 /offer/ 后面的数字；也可以直接传商品链接。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `alibaba1688.factories.search`。

---

网页版: https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/alibaba1688/factories/search/](https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
