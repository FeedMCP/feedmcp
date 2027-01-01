---
title: "1688 商品评价 API：每次 $0.025 | FeedMCP"
description: "一个 1688 商品的买家评价：内容、星级、时间、买的规格和件数、晒图，可只看好评、中评、差评、有图或有文字的，每页最多 20 条。 成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/alibaba1688/products/reviews/list/"
---
[数据接口](../../../../apis.md) / [1688](../../../alibaba1688.md)


# 1688 商品评价 API

一个 1688 商品的买家评价：内容、星级、时间、买的规格和件数、晒图，可只看好评、中评、差评、有图或有文字的，每页最多 20 条。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/alibaba1688/products/reviews/list` |
| ID | `alibaba1688.products.reviews.list` |
| 价格 | **$0.025** / 次 |
| 返回 | 一页 评论对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 一般要 20–45 秒，超时时间建议设 60 秒。评价多的商品可以翻页，不是每个商品都有下一页。买家没写字时，`text` 是平台填的默认好评。没有评价时返回空列表，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品 ID（/offer/ 后面的数字） |
| `url` | string | <span class="nw">二选一</span> | 商品链接 |
| `filter` | `all` / `positive` / `neutral` / `negative` / `with_photos` / `with_text` | 否 | 只看哪一类：all 全部、positive 好评、neutral 中评、negative 差评、with_photos 有图、with_text 有文字，默认 `all` |
| `sort` | `default` / `latest` | 否 | 排序：default 默认、latest 最新（只能和 filter=all 一起用），默认 `default` |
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
| `location` | string | 评价者所在省份或国家（京东、1688、亚马逊、速卖通） |
| `quantity` | number \| null | 买了几件（只有 1688） |
| `seller_reply` | string \| null | 商家回复（1688 和 Shopee，平台给了才有） |

## 什么时候扣费

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=alibaba1688.products.reviews.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/alibaba1688/products/reviews/list?id=675779294395" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/alibaba1688/products/reviews/list",
    params={"id": "675779294395"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/alibaba1688/products/reviews/list?id=675779294395", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "alibaba1688.products.reviews.list",
  "params": {
    "id": "675779294395"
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
        "id": "37002796891",
        "platform": "alibaba1688",
        "text": "发货快，包装严实 1",
        "created_at": "2026-11-12T09:10:29.000Z",
        "author": {
          "id": null,
          "name": "t**0"
        },
        "likes": null,
        "reply_count": null,
        "rating": 5,
        "variant": "颜色: 黑色, 类型: 单只装",
        "quantity": 2,
        "images": [
          "https://img.alicdn.com/imgextra/a.jpg"
        ],
        "location": null,
        "seller_reply": "感谢支持"
      },
      {
        "id": "37002796892",
        "platform": "alibaba1688",
        "text": "发货快，包装严实 2",
        "created_at": "2026-11-12T09:10:29.000Z",
        "author": {
          "id": null,
          "name": "t**0"
        },
        "likes": null,
        "reply_count": null,
        "rating": 5,
        "variant": "颜色: 黑色, 类型: 单只装",
        "quantity": 2,
        "images": [
          "https://img.alicdn.com/imgextra/a.jpg"
        ],
        "location": null,
        "seller_reply": null
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "alibaba1688.products.reviews.list",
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
- [1688 以图搜货](https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 店铺资料](https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [1688 店铺的商品](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 工厂搜索](https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 工厂的商品](https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0079
- [1688 工厂档案](https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### 1688 商品评价接口多少钱？

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 /offer/ 后面的数字；也可以直接传商品链接。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `alibaba1688.products.reviews.list`。

---

网页版: https://feedmcp.com/zh/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/alibaba1688/products/reviews/list/](https://feedmcp.com/zh/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
