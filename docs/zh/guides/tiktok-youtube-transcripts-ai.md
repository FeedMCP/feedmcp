---
title: "多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型 | FeedMCP"
description: "7 个平台统一同一种字幕格式，全部 $0.006/次，无字幕不扣费，解决云端 IP 抓字幕被封问题。"
canonical: "https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/"
---
[技术指南](../guides.md)


# 多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型

FeedMCP 为 **YouTube、TikTok、Instagram、X、LinkedIn、Reddit 和 Meta 广告** 提供统一的 `transcript` 字幕接口，全部 **$0.006/次**，返回全文 `text` 和带时间戳的分段 `segments`；无字幕或超长（AI 转写限 2 分钟内）均不收费。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [YouTube 视频字幕](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/youtube/videos/transcript/get` | $0.006 |
| [TikTok 视频字幕](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/tiktok/videos/transcript/get` | $0.006 |
| [Instagram 视频字幕](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/instagram/posts/transcript/get` | $0.006 |
| [X 视频字幕](https://feedmcp.com/zh/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/x/posts/transcript/get` | $0.006 |
| [Meta 广告视频字幕](https://feedmcp.com/zh/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/meta/ads/transcript/get` | $0.006 |

## 实现步骤

### 1. 按平台选择对应字幕接口

7 个平台接口返回结构完全一致，只需按平台切换路径即可复用同一套解析代码。

### 2. 传入视频链接或 ID 获取全文与时间戳

设置 `X-Max-Price: 0.006` 发起请求，拿到 `data.item.text` 和 `data.item.segments`。

### 3. 妥善处理 `not_found` 和 `video_too_long`

这两种返回均为 `charged: false`（不扣钱），跳过即可，不要死循环重试。

## 完整代码示例

```javascript
const API = "https://api.feedmcp.com";
const endpoints = {
  youtube: "/v1/youtube/videos/transcript/get",
  tiktok: "/v1/tiktok/videos/transcript/get",
  instagram: "/v1/instagram/posts/transcript/get",
  x: "/v1/x/posts/transcript/get",
  meta: "/v1/meta/ads/transcript/get",
};

export async function getTranscript(platform, id) {
  const url = new URL(API + endpoints[platform]);
  url.searchParams.set("id", id);
  const res = await fetch(url, {
    headers: {
      Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}`,
      "X-Max-Price": "0.006",
    },
  });
  const body = await res.json();
  if (body.code !== "ok") return null; // not_found / video_too_long are never charged
  return body.data.item;
}
```

## 费用估算

提取 50 条竞品视频或 Meta 广告的口播脚本总共只要 **$0.30**，非常适合批量喂给 Claude/GPT 拆解爆款脚本公式。

## 常见问题

### 跑完这份教程大概要花多少钱？

提取 50 条竞品视频或 Meta 广告的口播脚本总共只要 **$0.30**，非常适合批量喂给 Claude/GPT 拆解爆款脚本公式。

### 没有代码基础，能在 AI 里直接完成同样的事吗？

可以。把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)装进 Claude、Cursor 或 Cherry Studio 后，用自然语言即可完成同样的查询与汇总。

## 更多指南

- [小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 Python 调用抖音 API：拉热榜、抓评论与查星图达人报价](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 Python 自动采集微信公众号历史文章、阅读点赞数与留言](https://feedmcp.com/zh/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [X（Twitter）按条计费省钱指南：如何以 $0.0003/条 搭建低成本监控流](https://feedmcp.com/zh/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [生产级 AI Agent 防花超指南：Key 上限、X-Max-Price 与 Idempotency-Key](https://feedmcp.com/zh/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides

---

> 在线文档：[https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
