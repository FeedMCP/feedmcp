---
title: "Meta 广告视频字幕 API：每次 $0.006 | FeedMCP"
description: "Meta 广告库里一条视频广告说了什么，全文；先用平台字幕，没有就 AI 转写（2 分钟以内的视频）。 成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/meta/ads/transcript/get/"
---
[数据接口](../../../../apis.md) / [Meta 广告库](../../../meta.md)


# Meta 广告视频字幕 API

Meta 广告库里一条视频广告说了什么，全文；先用平台字幕，没有就 AI 转写（2 分钟以内的视频）。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/meta/ads/transcript/get` |
| ID | `meta.ads.transcript.get` |
| 价格 | **$0.006** / 次 |
| 返回 | 一个 字幕对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 先用广告自带的字幕，没有再 AI 转写（2 分钟以内的视频）。图片广告、没有人声的视频返回「对象不存在」，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 广告库 ID（链接 id= 后面的数字） |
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

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=meta.ads.transcript.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/meta/ads/transcript/get?id=974466855339122" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/meta/ads/transcript/get",
    params={"id": "974466855339122"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/meta/ads/transcript/get?id=974466855339122", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "meta.ads.transcript.get",
  "params": {
    "id": "974466855339122"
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
      "id": "974466855339122",
      "platform": "meta",
      "url": "https://www.facebook.com/ads/library/?id=974466855339122",
      "language": null,
      "text": "Try our new tent this weekend.",
      "segments": [],
      "duration_seconds": 44.1,
      "source": null
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "meta.ads.transcript.get",
    "platform": "meta",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "7f835da10e0c9a12",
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

## Meta 广告库的其他接口

- [Meta 广告搜索](https://feedmcp.com/zh/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004
- [Meta 广告主的广告](https://feedmcp.com/zh/apis/meta/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004
- [Meta 广告详情](https://feedmcp.com/zh/apis/meta/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004
- [Meta 广告主搜索](https://feedmcp.com/zh/apis/meta/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004

## 常见问题

### Meta 广告视频字幕接口多少钱？

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

广告用广告库链接里 id= 后面的数字；广告主用 Facebook 主页的数字 ID（广告里的 advertiser.id，或者用广告主搜索找）。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `meta.ads.transcript.get`。

## 相关问题解答与指南

- [指南：多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 API 导出 Meta、Google、LinkedIn 和 TikTok 广告库素材？](https://feedmcp.com/zh/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [云服务器跑 youtube-transcript-api 被封 IP 了怎么办？](https://feedmcp.com/zh/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/meta/ads/transcript/get/](https://feedmcp.com/zh/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
