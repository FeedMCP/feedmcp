---
title: "Threads 帖子的回复 API：每次 $0.003 | FeedMCP"
description: "一条帖子下的第一批回复：内容、时间、回复者和点赞数。 成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/threads/posts/replies/list/"
---
[数据接口](../../../../apis.md) / [Threads](../../../threads.md)


# Threads 帖子的回复 API

一条帖子下的第一批回复：内容、时间、回复者和点赞数。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/threads/posts/replies/list` |
| ID | `threads.posts.replies.list` |
| 价格 | **$0.003** / 次 |
| 返回 | 一页 评论对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 返回第一批回复（通常 15–20 条），暂时不能往后翻页。和帖子详情是同一次读取，价格相同。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `url` | string | <span class="nw">二选一</span> | 帖子链接 |
| `id` | string | <span class="nw">二选一</span> | 帖子短码 |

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
| `rating` | number \| null | 星级，1–5（只有 TikTok Shop 商品评价） |
| `variant` | string \| null | 买的规格（只有 TikTok Shop 商品评价） |
| `images` | string[] | 买家晒图（只有 TikTok Shop 商品评价） |
| `verified_purchase` | boolean \| null | 是否已验证购买（只有 TikTok Shop 商品评价） |

## 什么时候扣费

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=threads.posts.replies.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/threads/posts/replies/list?url=https%3A%2F%2Fwww.threads.com%2F%40beckylouise66%2Fpost%2FDf2f5lKiFDy" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/threads/posts/replies/list",
    params={"url": "https://www.threads.com/@beckylouise66/post/Df2f5lKiFDy"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/threads/posts/replies/list?url=https%3A%2F%2Fwww.threads.com%2F%40beckylouise66%2Fpost%2FDf2f5lKiFDy", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "threads.posts.replies.list",
  "params": {
    "url": "https://www.threads.com/@beckylouise66/post/Df2f5lKiFDy"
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
        "id": "Df2f5lKiFD2",
        "platform": "threads",
        "text": "First frost on the tent this morning 2",
        "created_at": "2025-11-18T19:06:40.000Z",
        "author": {
          "id": "frost.camper",
          "name": "Frost Camper"
        },
        "likes": 355,
        "reply_count": 12
      },
      {
        "id": "Df2f5lKiFD3",
        "platform": "threads",
        "text": "First frost on the tent this morning 3",
        "created_at": "2025-11-18T18:06:40.000Z",
        "author": {
          "id": "frost.camper",
          "name": "Frost Camper"
        },
        "likes": 355,
        "reply_count": 12
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "threads.posts.replies.list",
    "platform": "threads",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "7f835da10e0c9a12",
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

## Threads的其他接口

- [Threads 帖子搜索](https://feedmcp.com/zh/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Threads 帖子详情](https://feedmcp.com/zh/apis/threads/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Threads 账号资料](https://feedmcp.com/zh/apis/threads/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Threads 账号的帖子](https://feedmcp.com/zh/apis/threads/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004

## 常见问题

### Threads 帖子的回复接口多少钱？

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

帖子用链接（threads.com/@用户名/post/短码），也可以只传短码；账号用用户名（不带 @）。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `threads.posts.replies.list`。

## 相关问题解答与指南

- [有能查 Pinterest 图钉/画板和 Threads 公开帖子搜索的统一 API 吗？](https://feedmcp.com/zh/answers/pinterest-and-threads-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/threads/posts/replies/list/](https://feedmcp.com/zh/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
