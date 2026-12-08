---
title: "Reddit 视频字幕 API：每次 $0.006 | FeedMCP"
description: "Reddit 帖子里的视频说了什么，全文；用 Reddit 给自己托管的视频生成的字幕。 成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/reddit/posts/transcript/get/"
---
[数据接口](../../../../apis.md) / [Reddit](../../../reddit.md)


# Reddit 视频字幕 API

Reddit 帖子里的视频说了什么，全文；用 Reddit 给自己托管的视频生成的字幕。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/reddit/posts/transcript/get` |
| ID | `reddit.posts.transcript.get` |
| 价格 | **$0.006** / 次 |
| 返回 | 一个 字幕对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 用 Reddit 给自己托管的视频生成的字幕；外链视频（YouTube 等）没有。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 帖子 ID（链接 /comments/ 后面那串） |
| `url` | string | <span class="nw">二选一</span> | 视频或帖子链接 |
| `language` | string | 否 | 要哪种语言的字幕，两位语言代码，例如 en、zh、ja；不传就用视频的默认字幕 |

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

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=reddit.posts.transcript.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/reddit/posts/transcript/get?id=1gea6yx" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/reddit/posts/transcript/get",
    params={"id": "1gea6yx"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/reddit/posts/transcript/get?id=1gea6yx", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "reddit.posts.transcript.get",
  "params": {
    "id": "1gea6yx"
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
      "id": "1gea6yx",
      "platform": "reddit",
      "url": "https://www.reddit.com/comments/1gea6yx/",
      "language": "en",
      "text": "This is how you catch him.",
      "segments": [
        {
          "start": 0,
          "end": 1.5,
          "text": "This is how you catch him."
        }
      ],
      "duration_seconds": null,
      "source": "captions"
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "reddit.posts.transcript.get",
    "platform": "reddit",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "3ead3b299b6e8fb7",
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

## Reddit的其他接口

- [Reddit 帖子搜索](https://feedmcp.com/zh/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004
- [Reddit 版块的帖子](https://feedmcp.com/zh/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004
- [Reddit 帖子详情](https://feedmcp.com/zh/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004
- [Reddit 帖子的评论](https://feedmcp.com/zh/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004
- [Reddit 版块资料](https://feedmcp.com/zh/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004

## 常见问题

### Reddit 视频字幕接口多少钱？

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

版块用 r/ 后面的名字（不带 r/）；帖子用帖子链接，或者链接 /comments/ 后面那串短 ID。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `reddit.posts.transcript.get`。

## 相关问题解答与指南

- [指南：多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么让 AI 读取 Reddit 版块帖子、嵌套评论和视频字幕做市场调研？](https://feedmcp.com/zh/answers/can-ai-read-reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [GummySearch 太贵或 Reddit API 申请麻烦，怎么低成本挖 Reddit 用户痛点？](https://feedmcp.com/zh/answers/reddit-api-gummysearch-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/reddit/posts/transcript/get/](https://feedmcp.com/zh/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
