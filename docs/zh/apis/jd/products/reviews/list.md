---
title: "京东商品评价 API：每次 $0.025 | FeedMCP"
description: "一个京东商品的买家评价：内容、星级、时间、买的规格、图片、视频和追评，可只看好评、差评、有图或有追评的，每页约 10 条，可往后翻页。 成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/jd/products/reviews/list/"
---
[数据接口](../../../../apis.md) / [京东](../../../jd.md)


# 京东商品评价 API

一个京东商品的买家评价：内容、星级、时间、买的规格、图片、视频和追评，可只看好评、差评、有图或有追评的，每页约 10 条，可往后翻页。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/jd/products/reviews/list` |
| ID | `jd.products.reviews.list` |
| 价格 | **$0.025** / 次 |
| 返回 | 一页 评论对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 每页约 10 条，时间由北京时间换算成 UTC；昵称是京东打码后的。没有评价时返回空列表，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品 ID（item.jd.com/ 后面的数字） |
| `url` | string | <span class="nw">二选一</span> | 商品链接 |
| `filter` | `all` / `positive` / `neutral` / `negative` / `with_photos` / `with_videos` / `with_followup` | 否 | 只看哪一类：all 全部、positive 好评、neutral 中评、negative 差评、with_photos 有图、with_videos 有视频、with_followup 有追评，默认 `all` |
| `sort` | `default` / `latest` | 否 | 排序：default 默认、latest 最新，默认 `default` |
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
| `location` | string | 评价者所在省份或国家（京东、1688、亚马逊、速卖通） |
| `follow_up` | {text, created_at} | 追评（京东和速卖通，写了追评才有） |

## 什么时候扣费

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=jd.products.reviews.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/jd/products/reviews/list?id=100428822668" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/jd/products/reviews/list",
    params={"id": "100428822668"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/jd/products/reviews/list?id=100428822668", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "jd.products.reviews.list",
  "params": {
    "id": "100428822668"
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
        "id": "107032660253679531",
        "platform": "jd",
        "text": "保温效果不错 1",
        "created_at": "2026-12-07T04:17:40.000Z",
        "author": {
          "id": null,
          "name": "得***杯"
        },
        "likes": 1,
        "reply_count": 0,
        "rating": 5,
        "variant": "深空灰 500ml",
        "images": [
          "https://img30.360buyimg.com/n0/jfs/t1/a.jpg"
        ],
        "videos": [],
        "location": "浙江",
        "follow_up": {
          "text": "用了两周，杯盖有点松",
          "created_at": "2026-12-19T03:56:28.000Z"
        }
      },
      {
        "id": "107032660253679532",
        "platform": "jd",
        "text": "保温效果不错 2",
        "created_at": "2026-12-07T04:17:40.000Z",
        "author": {
          "id": null,
          "name": "得***杯"
        },
        "likes": 2,
        "reply_count": 0,
        "rating": 4,
        "variant": "深空灰 500ml",
        "images": [
          "https://img30.360buyimg.com/n0/jfs/t1/a.jpg"
        ],
        "videos": [],
        "location": "浙江",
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
    "endpoint": "jd.products.reviews.list",
    "platform": "jd",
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

## 京东的其他接口

- [京东商品搜索](https://feedmcp.com/zh/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [京东商品详情](https://feedmcp.com/zh/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.01
- [京东商品各规格价格和库存](https://feedmcp.com/zh/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0038 per item ($0.0038–0.076 a call)
- [京东店铺的商品](https://feedmcp.com/zh/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0079
- [京东商品详情图](https://feedmcp.com/zh/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025

## 常见问题

### 京东商品评价接口多少钱？

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 item.jd.com/ 后面的数字；也可以直接传商品链接。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `jd.products.reviews.list`。

---

网页版: https://feedmcp.com/zh/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/jd/products/reviews/list/](https://feedmcp.com/zh/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
