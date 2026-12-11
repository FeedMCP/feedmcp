---
title: "Meta 广告库 API：5 个接口，按次付费 | FeedMCP"
description: "Meta 广告库数据接口：广告主、广告和搜索，每次 $0.004 起，失败不收费，不需要 Meta 广告库账号。"
canonical: "https://feedmcp.com/zh/apis/meta/"
---
[数据接口](../apis.md) / Meta 广告库


# Meta 广告库数据 API

通过统一第三方 REST API 和远程 MCP 调用 5 个 Meta 广告库公开数据接口，覆盖广告主、广告和搜索，每次 **$0.004 起**，纯按次付费（无月费）、**失败不收费**。不需要 Meta 广告库账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 5 个接口

### 广告主（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Meta 广告主搜索](https://feedmcp.com/zh/apis/meta/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按名字找广告主（Facebook 主页）：主页 ID、名字、类别、点赞数、认证和关联的 Instagram，每次最多 15 个 | $0.004 |

### 广告（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Meta 广告搜索](https://feedmcp.com/zh/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜 Meta 广告库（Facebook、Instagram 等）里的广告：广告主、文案、图片视频、落地页、投放起止日期和投放平台，每页 30 条 | $0.004 |
| [Meta 广告主的广告](https://feedmcp.com/zh/apis/meta/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个广告主（Facebook 主页）在 Meta 广告库里的广告：文案、图片视频、落地页、投放起止日期和投放平台，每页 30 条 | $0.004 |
| [Meta 广告详情](https://feedmcp.com/zh/apis/meta/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | Meta 广告库里的一条广告：广告主、文案、标题、图片视频、落地页、投放起止日期、投放平台和是否还在投放 | $0.004 |

### 字幕（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Meta 广告视频字幕](https://feedmcp.com/zh/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | Meta 广告库里一条视频广告说了什么，全文；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） | $0.006 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Meta 广告库 MCP 专属接入页](https://feedmcp.com/zh/mcp/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看 Nike 最近在 Meta 广告库上投了哪些广告，挑展示量最高的 10 条，总结文案套路」
- 「搜一下 Meta 广告库里卖露营帐篷的广告，按广告主分组」
- 「这条广告投了多久、投在哪些地方」

## 常见问题

### Meta 广告库接口多少钱？

每次 $0.004 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 Meta 广告库账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

广告用广告库链接里 id= 后面的数字；广告主用 Facebook 主页的数字 ID（广告里的 advertiser.id，或者用广告主搜索找）。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 Meta 广告库？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条 Meta 广告库内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [指南：多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 API 导出 Meta、Google、LinkedIn 和 TikTok 广告库素材？](https://feedmcp.com/zh/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [云服务器跑 youtube-transcript-api 被封 IP 了怎么办？](https://feedmcp.com/zh/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用一套 API 同时监控竞品在 Meta、Google、TikTok 和 LinkedIn 投的广告？](https://feedmcp.com/zh/answers/track-competitor-ads-meta-google-tiktok-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/meta/](https://feedmcp.com/zh/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
