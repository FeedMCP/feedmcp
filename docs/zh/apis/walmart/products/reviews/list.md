---
title: "沃尔玛商品评价 API：每次 $0.006 | FeedMCP"
description: "一个沃尔玛商品的买家评价：标题、内容、星级、日期、有用数，以及是否已验证购买，一次最多 40 条，没有下一页。 成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/walmart/products/reviews/list/"
---
[数据接口](../../../../apis.md) / [沃尔玛](../../../walmart.md)


# 沃尔玛商品评价 API

一个沃尔玛商品的买家评价：标题、内容、星级、日期、有用数，以及是否已验证购买，一次最多 40 条，没有下一页。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/walmart/products/reviews/list` |
| ID | `walmart.products.reviews.list` |
| 价格 | **$0.006** / 次 |
| 返回 | 一页 评论对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 一次最多 40 条，没有下一页。时间只到日期，多数没有评价者昵称。一般 9–14 秒。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品 ID（/ip/ 后面的数字） |
| `url` | string | <span class="nw">二选一</span> | 商品链接 |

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

## 什么时候扣费

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=walmart.products.reviews.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/walmart/products/reviews/list?id=785624932" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/walmart/products/reviews/list",
    params={"id": "785624932"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/walmart/products/reviews/list?id=785624932", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "walmart.products.reviews.list",
  "params": {
    "id": "785624932"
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
        "id": "450063181",
        "platform": "walmart",
        "title": "Great bottle 1",
        "text": "Keeps water cold all day.",
        "created_at": "2026-11-17T00:00:00.000Z",
        "author": null,
        "likes": 1,
        "reply_count": null,
        "rating": 5,
        "images": [],
        "verified_purchase": true
      },
      {
        "id": "450063182",
        "platform": "walmart",
        "title": "Great bottle 2",
        "text": "Keeps water cold all day.",
        "created_at": "2026-11-17T00:00:00.000Z",
        "author": null,
        "likes": 1,
        "reply_count": null,
        "rating": 5,
        "images": [],
        "verified_purchase": true
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "walmart.products.reviews.list",
    "platform": "walmart",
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

## 沃尔玛的其他接口

- [沃尔玛商品搜索](https://feedmcp.com/zh/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [沃尔玛商品详情](https://feedmcp.com/zh/apis/walmart/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [沃尔玛类目商品](https://feedmcp.com/zh/apis/walmart/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003

## 常见问题

### 沃尔玛商品评价接口多少钱？

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 /ip/ 后面的数字；类目是类目链接末尾的数字，例如 3944_1089430_37807；也可以直接传链接。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `walmart.products.reviews.list`。

---

网页版: https://feedmcp.com/zh/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/walmart/products/reviews/list/](https://feedmcp.com/zh/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
