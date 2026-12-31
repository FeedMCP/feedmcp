---
title: "Facebook 视频字幕 API：每次 $0.006 | FeedMCP"
description: "Facebook 视频帖或 Reel 说了什么，全文；先用平台字幕，没有就 AI 转写（2 分钟以内的视频）。 成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/facebook/posts/transcript/get/"
---
[数据接口](../../../../apis.md) / [Facebook](../../../facebook.md)


# Facebook 视频字幕 API

Facebook 视频帖或 Reel 说了什么，全文；先用平台字幕，没有就 AI 转写（2 分钟以内的视频）。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/facebook/posts/transcript/get` |
| ID | `facebook.posts.transcript.get` |
| 价格 | **$0.006** / 次 |
| 返回 | 一个 字幕对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 先用平台字幕，没有再 AI 转写，只做 2 分钟以内的视频，更长的返回 `video_too_long`，不收费。不是视频的帖子、没有人声的视频返回「对象不存在」，也不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `url` | string | 是 | 视频帖或 Reel 的链接（facebook.com/reel/… 或 …/videos/…） |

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

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=facebook.posts.transcript.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/facebook/posts/transcript/get?url=https%3A%2F%2Fwww.facebook.com%2Freel%2F1642896987033119" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/facebook/posts/transcript/get",
    params={"url": "https://www.facebook.com/reel/1642896987033119"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/facebook/posts/transcript/get?url=https%3A%2F%2Fwww.facebook.com%2Freel%2F1642896987033119", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "facebook.posts.transcript.get",
  "params": {
    "url": "https://www.facebook.com/reel/1642896987033119"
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
      "id": "1642896987033119",
      "platform": "facebook",
      "url": "https://www.facebook.com/reel/1642896987033119",
      "language": null,
      "text": "Pack light and start before sunrise.",
      "segments": [],
      "duration_seconds": null,
      "source": null
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "facebook.posts.transcript.get",
    "platform": "facebook",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "b9df6b08efe95614",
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

## Facebook的其他接口

- [Facebook 公开主页](https://feedmcp.com/zh/apis/facebook/pages/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Facebook 主页的帖子](https://feedmcp.com/zh/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Facebook 帖子详情](https://feedmcp.com/zh/apis/facebook/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Facebook 帖子的评论](https://feedmcp.com/zh/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Facebook Marketplace 搜索](https://feedmcp.com/zh/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Facebook Marketplace 商品详情](https://feedmcp.com/zh/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003

## 常见问题

### Facebook 视频字幕接口多少钱？

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

公开主页用 facebook.com/ 后面的名字或数字 ID，也可以直接传主页链接；帖子用帖子链接。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `facebook.posts.transcript.get`。

---

网页版: https://feedmcp.com/zh/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/facebook/posts/transcript/get/](https://feedmcp.com/zh/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
