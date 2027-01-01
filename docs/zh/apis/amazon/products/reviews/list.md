---
title: "亚马逊商品评价 API：每次 $0.006 | FeedMCP"
description: "一个亚马逊商品页上展示的买家评价：标题、内容、星级、时间、有用数，以及是否已验证购买，通常十条左右。 成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/amazon/products/reviews/list/"
---
[数据接口](../../../../apis.md) / [亚马逊](../../../amazon.md)


# 亚马逊商品评价 API

一个亚马逊商品页上展示的买家评价：标题、内容、星级、时间、有用数，以及是否已验证购买，通常十条左右。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/amazon/products/reviews/list` |
| ID | `amazon.products.reviews.list` |
| 价格 | **$0.006** / 次 |
| 返回 | 一页 评论对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 返回商品页上展示的评价（一般 10 条左右），没有下一页；完整评价要登录亚马逊才能看，所以取不到。美国站以外一般要 10–20 秒，超时时间建议设 60 秒。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品 ID，即 ASIN（/dp/ 后面的 10 位） |
| `url` | string | <span class="nw">二选一</span> | 商品链接 |
| `country` | `US` / `GB` / `DE` / `FR` / `IT` / `ES` / `CA` / `AU` / `IN` / `JP` / `SG` | 否 | 亚马逊国家站，默认 US；传商品链接时以链接为准，默认 `US` |

## 返回字段

`data.items` 是一组「评论」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 评论 ID |
| `platform` | string | 平台 |
| `text` | string \| null | 评论内容 |
| `created_at` | string \| null | 发布时间，ISO 8601，UTC |
| `author.id` | string \| null | 评论者 ID（公众号留言没有） |
| `author.name` | string \| null | 评论者昵称 |
| `likes` | number \| null | 点赞数（Reddit 是得分，Facebook 是表情回应数） |
| `reply_count` | number \| null | 回复数 |
| `replies_token` | string \| null | 取这条评论的回复要传的令牌（只有 YouTube，传给[评论的回复](https://feedmcp.com/zh/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)） |
| `rating` | number \| null | 星级，1–5（只有商品评价） |
| `variant` | string \| null | 买的规格（只有商品评价） |
| `images` | string[] | 买家晒图（只有商品评价） |
| `verified_purchase` | boolean \| null | 是否已验证购买（TikTok Shop、亚马逊、沃尔玛和 Shopee 的商品评价） |
| `title` | string | 评价标题（亚马逊、沃尔玛和 Google 购物） |
| `location` | string | 评价者所在省份或国家（京东、1688、亚马逊、速卖通） |

## 什么时候扣费

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=amazon.products.reviews.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/amazon/products/reviews/list?id=B07J2Z5DBM" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/amazon/products/reviews/list",
    params={"id": "B07J2Z5DBM"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/amazon/products/reviews/list?id=B07J2Z5DBM", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "amazon.products.reviews.list",
  "params": {
    "id": "B07J2Z5DBM"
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
    "items": [
      {
        "id": "R3669JL84CNQA1",
        "platform": "amazon",
        "title": "Great bottle 1",
        "text": "Does not spill and keeps water cold.",
        "created_at": "2026-11-18T00:00:00.000Z",
        "author": {
          "id": "AG7U7UELX6ZGLSL73EUUAUEDUBIA",
          "name": "Trail Mia"
        },
        "likes": 12,
        "reply_count": null,
        "rating": 5,
        "variant": null,
        "images": [],
        "verified_purchase": true,
        "location": "United States"
      },
      {
        "id": "R3669JL84CNQA2",
        "platform": "amazon",
        "title": "Great bottle 2",
        "text": "Does not spill and keeps water cold.",
        "created_at": "2026-11-18T00:00:00.000Z",
        "author": {
          "id": "AG7U7UELX6ZGLSL73EUUAUEDUBIA",
          "name": "Trail Mia"
        },
        "likes": 12,
        "reply_count": null,
        "rating": 5,
        "variant": null,
        "images": [],
        "verified_purchase": true,
        "location": "United States"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "amazon.products.reviews.list",
    "platform": "amazon",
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

## 亚马逊的其他接口

- [亚马逊商品搜索](https://feedmcp.com/zh/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.01
- [亚马逊商品详情](https://feedmcp.com/zh/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [亚马逊商品历史价格](https://feedmcp.com/zh/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [亚马逊各卖家报价](https://feedmcp.com/zh/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [亚马逊商品库存](https://feedmcp.com/zh/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0087
- [亚马逊卖家的商品](https://feedmcp.com/zh/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [亚马逊畅销榜](https://feedmcp.com/zh/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [亚马逊类目商品](https://feedmcp.com/zh/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03

## 常见问题

### 亚马逊商品评价接口多少钱？

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是 ASIN：商品链接 /dp/ 后面的 10 位字母数字；也可以直接传商品链接，国家站以链接为准。卖家 ID 以 A 开头，在链接的 seller= 或 me= 后面。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `amazon.products.reviews.list`。

---

网页版: https://feedmcp.com/zh/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/amazon/products/reviews/list/](https://feedmcp.com/zh/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
