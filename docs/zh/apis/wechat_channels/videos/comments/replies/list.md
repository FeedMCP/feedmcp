---
title: "视频号评论的回复 API：每次 $0.025 | FeedMCP"
description: "一条视频号评论下面的回复：内容、时间、回复者和点赞数，可往后翻页。 成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/wechat_channels/videos/comments/replies/list/"
---
[数据接口](../../../../../apis.md) / [视频号](../../../../wechat_channels.md)


# 视频号评论的回复 API

一条视频号评论下面的回复：内容、时间、回复者和点赞数，可往后翻页。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/wechat_channels/videos/comments/replies/list` |
| ID | `wechat_channels.videos.comments.replies.list` |
| 价格 | **$0.025** / 次 |
| 返回 | 一页 评论对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 是 | 评论 ID（评论列表里的 id） |
| `post_id` | string | 是 | 这条评论所在作品的 ID，和取评论时传的一样 |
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
| `rating` | number \| null | 星级，1–5（只有 TikTok Shop 商品评价） |
| `variant` | string \| null | 买的规格（只有 TikTok Shop 商品评价） |
| `images` | string[] | 买家晒图（只有 TikTok Shop 商品评价） |
| `verified_purchase` | boolean \| null | 是否已验证购买（只有 TikTok Shop 商品评价） |

## 什么时候扣费

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=wechat_channels.videos.comments.replies.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/wechat_channels/videos/comments/replies/list?id=15058732371329359498&post_id=15058726671859124766" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/wechat_channels/videos/comments/replies/list",
    params={"id": "15058732371329359498","post_id": "15058726671859124766"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/wechat_channels/videos/comments/replies/list?id=15058732371329359498&post_id=15058726671859124766", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "wechat_channels.videos.comments.replies.list",
  "params": {
    "id": "15058732371329359498",
    "post_id": "15058726671859124766"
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
        "id": "15058756219202177251",
        "platform": "wechat_channels",
        "text": "同去 1",
        "created_at": "2025-11-18T21:05:40.000Z",
        "author": {
          "id": "v5_mock1@stranger",
          "name": "读者1"
        },
        "likes": 2,
        "reply_count": null
      },
      {
        "id": "15058756219202177252",
        "platform": "wechat_channels",
        "text": "同去 2",
        "created_at": "2025-11-18T21:04:40.000Z",
        "author": {
          "id": "v5_mock2@stranger",
          "name": "读者2"
        },
        "likes": 2,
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
    "endpoint": "wechat_channels.videos.comments.replies.list",
    "platform": "wechat_channels",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "78a30834bab340f8",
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

## 视频号的其他接口

- [视频号账号资料](https://feedmcp.com/zh/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [视频号账号的作品](https://feedmcp.com/zh/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [视频号作品详情](https://feedmcp.com/zh/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [视频号作品评论](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [视频号视频搜索](https://feedmcp.com/zh/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03（自动选择备用线路时 $0.11）
- [视频号直播回放](https://feedmcp.com/zh/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.09

## 常见问题

### 视频号评论的回复接口多少钱？

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

账号用 v2_ 开头、@finder 结尾的视频号 ID；作品用纯数字的作品 ID（账号作品列表里的 id），或视频搜索结果里的 id（export/ 开头）。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `wechat_channels.videos.comments.replies.list`。

## 相关问题解答与指南

- [指南：微信视频号有 API 吗？用 Python 定期跟踪账号作品、评论与直播回放（2026）](https://feedmcp.com/zh/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [有能读取微信视频号作品、评论和直播回放的 API 或 MCP 吗？](https://feedmcp.com/zh/answers/can-ai-read-wechat-channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/wechat_channels/videos/comments/replies/list/](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
