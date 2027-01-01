---
title: "Google 购物商品评价 API：每次 $0.003 | FeedMCP"
description: "一个 Google 购物商品的买家评价，Google 把各家网站的评价合在一起：标题、内容、星级、大概日期、评价者和来自哪个网站，可按星级筛选、按最新排序，每页 20 条。 成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/google_shopping/products/reviews/list/"
---
[数据接口](../../../../apis.md) / [Google 购物](../../../google_shopping.md)


# Google 购物商品评价 API

一个 Google 购物商品的买家评价，Google 把各家网站的评价合在一起：标题、内容、星级、大概日期、评价者和来自哪个网站，可按星级筛选、按最新排序，每页 20 条。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/google_shopping/products/reviews/list` |
| ID | `google_shopping.products.reviews.list` |
| 价格 | **$0.003** / 次 |
| 返回 | 一页 评论对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 评价是 Google 从各家网站收来的，`source` 是哪个网站。Google 只写「几个月前」，`created_at` 是按它推算的大概日期。翻页时不用再传筛选和排序，会沿用第一页的。没有评价时返回空列表，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 是 | 商品 ID：google_shopping.products.search 结果里的 id，要选 multi_store 是 true 的 |
| `country` | `US` / `GB` / `CA` / `AU` / `NZ` / `IE` / `DE` / `AT` / `CH` / `FR` / `BE` / `NL` / `IT` / `ES` / `PT` / `SE` / `NO` / `DK` / `FI` / `PL` / `CZ` / `GR` / `TR` / `AE` / `SA` / `ZA` / `IN` / `JP` / `KR` / `TW` / `HK` / `SG` / `MY` / `TH` / `VN` / `PH` / `ID` / `BR` / `MX` / `AR` / `CL` / `CO` | 否 | 哪个国家或地区，默认 US，要和搜索时一样；价格用当地货币，默认 `US` |
| `rating` | integer | 否 | 只看几星的评价，1–5；不传看全部 |
| `sort` | `default` / `latest` | 否 | 排序：default 最相关、latest 最新，默认 `default` |
| `cursor` | string | 否 | 翻页游标。第一页不传；下一页传上一页返回的 page.next_cursor。每一页单独计费 |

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
| `source` | string \| null | 评价来自哪个网站（只有 Google 购物） |

## 什么时候扣费

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=google_shopping.products.reviews.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_shopping/products/reviews/list?id=8872191029708993919" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_shopping/products/reviews/list",
    params={"id": "8872191029708993919"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_shopping/products/reviews/list?id=8872191029708993919", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "google_shopping.products.reviews.list",
  "params": {
    "id": "8872191029708993919"
  },
  "max_price": "0.003"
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
        "id": "PR_3P_1",
        "platform": "google_shopping",
        "title": "Great sound 1",
        "text": "Comfortable and easy to pair.",
        "rating": 5,
        "source": "example.com",
        "created_at": "2026-12-02T14:39:54.135Z",
        "author": {
          "id": null,
          "name": "Trail Mia"
        },
        "likes": null,
        "reply_count": null
      },
      {
        "id": "PR_3P_2",
        "platform": "google_shopping",
        "title": "Great sound 2",
        "text": "Comfortable and easy to pair.",
        "rating": 5,
        "source": "example.com",
        "created_at": "2026-11-02T14:39:54.135Z",
        "author": {
          "id": null,
          "name": "Trail Mia"
        },
        "likes": null,
        "reply_count": null
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "google_shopping.products.reviews.list",
    "platform": "google_shopping",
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

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## Google 购物的其他接口

- [Google 购物搜索](https://feedmcp.com/zh/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Google 购物各店报价](https://feedmcp.com/zh/apis/google_shopping/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Google 购物历史价格](https://feedmcp.com/zh/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003

## 常见问题

### Google 购物商品评价接口多少钱？

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

搜索用关键词，用 country 选国家；查各店报价、评价和历史价格用搜索结果里的 id，选 multi_store 是 true 的。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `google_shopping.products.reviews.list`。

---

网页版: https://feedmcp.com/zh/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/google_shopping/products/reviews/list/](https://feedmcp.com/zh/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
