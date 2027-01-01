---
title: "Shopee 商品评价 API：每次 $0.0203 | FeedMCP"
description: "一个 Shopee 商品的买家评价：星级、内容、日期、买的规格、图片、视频和卖家回复，每页约 20 条，可往后翻页。默认从五星往一星给，看差评请用 rating；不少买家只打星、没写字。 成功取到数据一次 $0.0203。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/shopee/products/reviews/list/"
---
[数据接口](../../../../apis.md) / [Shopee](../../../shopee.md)


# Shopee 商品评价 API

一个 Shopee 商品的买家评价：星级、内容、日期、买的规格、图片、视频和卖家回复，每页约 20 条，可往后翻页。默认从五星往一星给，看差评请用 rating；不少买家只打星、没写字。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/shopee/products/reviews/list` |
| ID | `shopee.products.reviews.list` |
| 价格 | **$0.0203** / 次 |
| 返回 | 一页 评论对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 多数 5–10 秒，印尼站要 35 秒以上，超时时间建议设 60 秒。不传 `rating` 时先给五星，差评在很后面，直接传 `rating=1` 或 `2` 更省钱。买家只打星没写字时 `text` 为 null，照样算一条。商品没有评价时不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品 ID，写成「店铺 ID.商品 ID」（搜索结果里的 id） |
| `url` | string | <span class="nw">二选一</span> | 商品链接（shopee.sg/product/… 或 …-i.店铺ID.商品ID） |
| `country` | `SG` / `MY` / `TH` / `PH` / `VN` / `ID` / `TW` / `BR` / `MX` | 否 | 商品在哪个国家站，用 id 时要传对；用 url 时以链接为准，默认 `SG` |
| `rating` | integer | 否 | 只看某个星级，1–5；不传就是全部 |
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
| `videos` | string[] | 买家视频（京东和 Shopee 评价，有视频时才有） |
| `seller_reply` | string \| null | 商家回复（1688 和 Shopee，平台给了才有） |

## 什么时候扣费

成功取到数据一次 $0.0203。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=shopee.products.reviews.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/shopee/products/reviews/list?id=365724912.9329460325" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/shopee/products/reviews/list",
    params={"id": "365724912.9329460325"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/shopee/products/reviews/list?id=365724912.9329460325", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "shopee.products.reviews.list",
  "params": {
    "id": "365724912.9329460325"
  },
  "max_price": "0.0203"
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
        "id": "6985573101",
        "platform": "shopee",
        "text": "Good quality 1",
        "created_at": "2026-12-21T06:09:27.000Z",
        "author": {
          "id": null,
          "name": "a*****b"
        },
        "likes": null,
        "reply_count": null,
        "rating": 4,
        "variant": "WHITE,3pcs",
        "images": [
          "https://down-sg.img.susercontent.com/file/a"
        ],
        "videos": [],
        "verified_purchase": true,
        "seller_reply": null
      },
      {
        "id": "6985573102",
        "platform": "shopee",
        "text": "Good quality 2",
        "created_at": "2026-12-21T06:09:27.000Z",
        "author": {
          "id": null,
          "name": "a*****b"
        },
        "likes": null,
        "reply_count": null,
        "rating": 4,
        "variant": "WHITE,3pcs",
        "images": [
          "https://down-sg.img.susercontent.com/file/a"
        ],
        "videos": [],
        "verified_purchase": true,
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
    "endpoint": "shopee.products.reviews.list",
    "platform": "shopee",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0203",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## Shopee的其他接口

- [Shopee 商品搜索](https://feedmcp.com/zh/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0099
- [Shopee 商品资料和规格](https://feedmcp.com/zh/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003

## 常见问题

### Shopee 商品评价接口多少钱？

成功取到数据一次 $0.0203。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 写成「店铺 ID.商品 ID」，例如 365724912.9329460325，就是搜索结果里的 id，要和 country 一起传；直接传商品链接更省事，国家站以链接为准。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `shopee.products.reviews.list`。

---

网页版: https://feedmcp.com/zh/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/shopee/products/reviews/list/](https://feedmcp.com/zh/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
