---
title: "1688 店铺资料 API：每次 $0.006 | FeedMCP"
description: "一家 1688 店铺的名称、服务评分、粉丝数、开店年数、实力商家和超级工厂标识、买家印象标签和基本信息，传店里任意一个商品的链接也能查。 成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/alibaba1688/shops/get/"
---
[数据接口](../../../apis.md) / [1688](../../alibaba1688.md)


# 1688 店铺资料 API

一家 1688 店铺的名称、服务评分、粉丝数、开店年数、实力商家和超级工厂标识、买家印象标签和基本信息，传店里任意一个商品的链接也能查。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/alibaba1688/shops/get` |
| ID | `alibaba1688.shops.get` |
| 价格 | **$0.006** / 次 |
| 返回 | 一个 店铺对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 手上没有会员编号时，传店里任意一个商品的链接就行，会慢一些（10–25 秒），超时时间建议设 60 秒。返回的 `id` 可以接着查店铺商品和工厂档案。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 卖家会员编号（一般以 b2b- 开头），或这家店一个商品的 ID |
| `url` | string | <span class="nw">二选一</span> | 带 memberId= 的店铺链接，或这家店一个商品的链接 |

## 返回字段

`data.item` 是一个「店铺」对象，所有平台字段相同：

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
| `impressions` | {name, count}[] | 买家印象标签和提到的次数 |
| `attributes` | {name, value}[] | 店铺基本信息，例如成立时间、企业面积 |

## 什么时候扣费

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=alibaba1688.shops.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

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

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "alibaba1688.shops.get",
  "params": {
    "id": "b2b-221305055870519f50"
  },
  "max_price": "0.006"
}
```

## 返回示例

示例数据是虚构的，格式和真实返回一致。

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

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## 1688的其他接口

- [1688 商品搜索](https://feedmcp.com/zh/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.01
- [1688 商品详情](https://feedmcp.com/zh/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.01
- [1688 商品评价](https://feedmcp.com/zh/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 以图搜货](https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 店铺的商品](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 工厂搜索](https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 工厂的商品](https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0079
- [1688 工厂档案](https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### 1688 店铺资料接口多少钱？

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 /offer/ 后面的数字；也可以直接传商品链接。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `alibaba1688.shops.get`。

---

网页版: https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/alibaba1688/shops/get/](https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
