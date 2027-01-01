---
title: "速卖通商品评价 API：每次 $0.006 | FeedMCP"
description: "一个速卖通商品的买家评价：英文译文和原文、星级、日期、买的规格、买家国家、图片、有用数和追评，每页 20 条，可往后翻页。 成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/aliexpress/products/reviews/list/"
---
[数据接口](../../../../apis.md) / [速卖通](../../../aliexpress.md)


# 速卖通商品评价 API

一个速卖通商品的买家评价：英文译文和原文、星级、日期、买的规格、买家国家、图片、有用数和追评，每页 20 条，可往后翻页。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/aliexpress/products/reviews/list` |
| ID | `aliexpress.products.reviews.list` |
| 价格 | **$0.006** / 次 |
| 返回 | 一页 评论对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `text` 是平台给的英文译文，原文在 `original_text`；买家本来就用英文写的只有 `text`。昵称是平台打码后的，时间只到日期。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品 ID（/item/ 后面的数字） |
| `url` | string | <span class="nw">二选一</span> | 商品链接 |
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
| `original_text` | string | 评价人写的原文；只有速卖通，text 是英文译文时才有 |
| `location` | string | 评价者所在省份或国家（京东、1688、亚马逊、速卖通） |
| `follow_up` | {text, created_at} | 追评（京东和速卖通，写了追评才有） |

## 什么时候扣费

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=aliexpress.products.reviews.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/aliexpress/products/reviews/list?id=1005008148860952" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/aliexpress/products/reviews/list",
    params={"id": "1005008148860952"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/aliexpress/products/reviews/list?id=1005008148860952", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "aliexpress.products.reviews.list",
  "params": {
    "id": "1005008148860952"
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
        "id": "60098940583325161",
        "platform": "aliexpress",
        "text": "Arrived quickly and works well 1",
        "created_at": "2026-11-17T00:00:00.000Z",
        "author": {
          "id": null,
          "name": "U***r"
        },
        "likes": 2,
        "reply_count": null,
        "rating": 5,
        "variant": "Color:black",
        "images": [
          "https://ae-pic-a1.aliexpress-media.com/kf/d.jpg"
        ],
        "location": "US",
        "follow_up": null
      },
      {
        "id": "60098940583325162",
        "platform": "aliexpress",
        "text": "Arrived quickly and works well 2",
        "original_text": "Llegó rápido y funciona bien",
        "created_at": "2026-11-17T00:00:00.000Z",
        "author": {
          "id": null,
          "name": "U***r"
        },
        "likes": 2,
        "reply_count": null,
        "rating": 5,
        "variant": "Color:black",
        "images": [
          "https://ae-pic-a1.aliexpress-media.com/kf/d.jpg"
        ],
        "location": "ES",
        "follow_up": null
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "aliexpress.products.reviews.list",
    "platform": "aliexpress",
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

## 速卖通的其他接口

- [速卖通商品搜索](https://feedmcp.com/zh/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [速卖通商品详情](https://feedmcp.com/zh/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### 速卖通商品评价接口多少钱？

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 /item/ 后面的数字；也可以直接传商品链接。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `aliexpress.products.reviews.list`。

---

网页版: https://feedmcp.com/zh/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/aliexpress/products/reviews/list/](https://feedmcp.com/zh/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
