---
title: "Instagram 视频字幕 API：每次 $0.006 | FeedMCP"
description: "Instagram Reel 或视频帖说了什么：全文和带时间的分段；AI 转写，只做 2 分钟以内的视频。 成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/instagram/posts/transcript/get/"
---
[数据接口](../../../../apis.md) / [Instagram](../../../instagram.md)


# Instagram 视频字幕 API

Instagram Reel 或视频帖说了什么：全文和带时间的分段；AI 转写，只做 2 分钟以内的视频。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/instagram/posts/transcript/get` |
| ID | `instagram.posts.transcript.get` |
| 价格 | **$0.006** / 次 |
| 返回 | 一个 字幕对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> AI 转写，只做 2 分钟以内的视频，更长的返回 `video_too_long`，不收费。视频没有人声时返回「对象不存在」，也不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 帖子短码（/reel/ 或 /p/ 后面那串） |
| `url` | string | <span class="nw">二选一</span> | 视频或帖子链接 |

## 返回字段

`data.item` 是一个「字幕」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 视频或帖子的 ID，和这个平台详情接口用的一样 |
| `platform` | string | 平台 |
| `url` | string \| null | 视频或帖子链接 |
| `language` | string \| null | 字幕语言（平台给的时候才有） |
| `text` | string | 字幕全文 |
| `segments` | {start, end, text}[] | 带时间的分段，单位秒（YouTube、TikTok、Instagram、Reddit 有，其他平台为空） |
| `duration_seconds` | number \| null | 视频时长（秒） |
| `source` | 'captions' \| 'ai' \| null | captions 平台自带字幕、ai AI 转写、null 不确定 |

## 什么时候扣费

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=instagram.posts.transcript.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/instagram/posts/transcript/get?id=DPGqRCPjdGs" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/instagram/posts/transcript/get",
    params={"id": "DPGqRCPjdGs"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/instagram/posts/transcript/get?id=DPGqRCPjdGs", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "instagram.posts.transcript.get",
  "params": {
    "id": "DPGqRCPjdGs"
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
      "id": "DPGqRCPjdGs",
      "platform": "instagram",
      "url": "https://www.instagram.com/reel/DPGqRCPjdGs/",
      "language": null,
      "text": "I like the color.",
      "segments": [
        {
          "start": 0.38,
          "end": 1.48,
          "text": "I like the color."
        }
      ],
      "duration_seconds": 8.7,
      "source": "ai"
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "instagram.posts.transcript.get",
    "platform": "instagram",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "8bd8434b57eaa0be",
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

## Instagram的其他接口

- [Instagram 账号资料](https://feedmcp.com/zh/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Instagram 账号的帖子](https://feedmcp.com/zh/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Instagram 帖子详情](https://feedmcp.com/zh/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Instagram 帖子评论](https://feedmcp.com/zh/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Instagram 话题下的帖子](https://feedmcp.com/zh/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Instagram Reels 搜索](https://feedmcp.com/zh/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Instagram 评论的回复](https://feedmcp.com/zh/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Instagram 账号搜索](https://feedmcp.com/zh/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### Instagram 视频字幕接口多少钱？

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

帖子用链接 /p/ 或 /reel/ 后面的短码，也可以直接传链接；账号用用户名（不带 @）。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `instagram.posts.transcript.get`。

## 相关问题解答与指南

- [指南：多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [不需要 Instagram 账号登录，怎么让 AI 读取 Instagram 帖子、Reels 和评论？](https://feedmcp.com/zh/answers/can-ai-read-instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么导出 Instagram 公开账号的历史帖子和评论数据？](https://feedmcp.com/zh/answers/export-instagram-posts-and-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/instagram/posts/transcript/get/](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
