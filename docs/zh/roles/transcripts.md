---
title: "短视频与长视频字幕/逐字稿提取 API（8 个接口，$0.006 起） | FeedMCP"
description: "免下载视频文件：直接提取 TikTok、YouTube、Instagram Reels、X、Reddit、LinkedIn 及 Meta 广告视频的纯文本逐字稿与时间戳字幕。"
canonical: "https://feedmcp.com/zh/roles/transcripts/"
---
[数据接口](../apis.md) / [按数据类型](../roles.md)


# 短视频与长视频字幕/逐字稿提取 API

给 AI 喂一条视频最省 Token 的方式不是传几十 MB 的视频文件，而是直接读取它的逐字稿（Transcript）。FeedMCP 提供 7 个平台的统一字幕提取接口，返回完整文本 `text` 与分段时间戳 `segments`，每次调用 **$0.006**，无字幕或超出转写时长上限时不收费。

## 全部 8 个接口与价格

| 平台 | 接口 | ID | 每次价格 |
| --- | --- | --- | --- |
| [YouTube](https://feedmcp.com/zh/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [YouTube 视频字幕](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `youtube.videos.transcript.get` | $0.006 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok 视频字幕](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.videos.transcript.get` | $0.006 |
| [Instagram](https://feedmcp.com/zh/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Instagram 视频字幕](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `instagram.posts.transcript.get` | $0.006 |
| [X（Twitter）](https://feedmcp.com/zh/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [X 视频字幕](https://feedmcp.com/zh/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `x.posts.transcript.get` | $0.006 |
| [LinkedIn](https://feedmcp.com/zh/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [LinkedIn 视频字幕](https://feedmcp.com/zh/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `linkedin.posts.transcript.get` | $0.006 |
| [Reddit](https://feedmcp.com/zh/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Reddit 视频字幕](https://feedmcp.com/zh/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `reddit.posts.transcript.get` | $0.006 |
| [Meta 广告库](https://feedmcp.com/zh/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Meta 广告视频字幕](https://feedmcp.com/zh/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `meta.ads.transcript.get` | $0.006 |
| [Facebook](https://feedmcp.com/zh/apis/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Facebook 视频字幕](https://feedmcp.com/zh/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `facebook.posts.transcript.get` | $0.006 |

## 在 AI（MCP）里直接这样说

将 FeedMCP 的 [远程 MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)（`https://api.feedmcp.com/mcp`）添加到 Claude Code、Cursor、WorkBuddy 或 DeepSeek 后，可以直接说：

> 提取这 5 条爆款 TikTok 和 YouTube 视频的逐字稿，拆解它们前 3 秒的开头钩子（Hook）和文案结构

## 常见问题

### 短视频与长视频字幕/逐字稿提取 API覆盖哪些平台？多少钱一次？

共包含 **8 个跨平台统一接口**，单次调用 **$0.006 起**，按次付费、无月费，失败或超时不扣费。新用户注册即送 $0.10 免费试用额度。

### 不同平台返回的字段格式一样吗？

一样。FeedMCP 已把不同平台的原始数据清洗为统一的 [标准返回对象](https://feedmcp.com/zh/docs/objects/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)，你的代码或 AI Agent 无需为每个平台单独写解析器。

## 其他数据类型

- [跨平台社媒评论与楼中楼回复提取 API](https://feedmcp.com/zh/roles/comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [全网实时热搜榜与关键词趋势指数 API](https://feedmcp.com/zh/roles/trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [跨平台竞品广告库检索 API（Meta / Google / TikTok / LinkedIn）](https://feedmcp.com/zh/roles/ads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [达人营销与博主报价 API（抖音星图 & 小红书蒲公英）](https://feedmcp.com/zh/roles/creators/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [多平台社媒关键词搜索与品牌提及监测 API](https://feedmcp.com/zh/roles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [电商商品与买家评价 API（京东、1688、拼多多、闲鱼、亚马逊、eBay、TikTok Shop 等）](https://feedmcp.com/zh/roles/ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)

---

网页版: https://feedmcp.com/zh/roles/transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles

---

> 在线文档：[https://feedmcp.com/zh/roles/transcripts/](https://feedmcp.com/zh/roles/transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
