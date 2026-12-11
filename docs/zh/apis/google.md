---
title: "Google 广告透明中心 API：3 个接口，按次付费 | FeedMCP"
description: "Google 广告透明中心数据接口：广告主、广告和搜索，每次 $0.004 起，失败不收费，不需要 Google 广告透明中心账号。"
canonical: "https://feedmcp.com/zh/apis/google/"
---
[数据接口](../apis.md) / Google 广告透明中心


# Google 广告透明中心数据 API

通过统一第三方 REST API 和远程 MCP 调用 3 个 Google 广告透明中心公开数据接口，覆盖广告主、广告和搜索，每次 **$0.004 起**，纯按次付费（无月费）、**失败不收费**。不需要 Google 广告透明中心账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 3 个接口

### 广告主（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Google 广告主搜索](https://feedmcp.com/zh/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按名字找 Google 广告透明中心里的广告主：广告主 ID、名字、所在国家和大约有多少条广告，每次最多 10 个 | $0.004 |

### 广告（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Google 广告主的广告](https://feedmcp.com/zh/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | Google 广告透明中心里一个广告主的广告：格式（文字、图片、视频）、首次和最近投放时间、预览图，每页 40 条；可按国家和格式筛选 | $0.004 |
| [Google 广告详情](https://feedmcp.com/zh/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | Google 广告透明中心里的一条广告：标题、描述、图片、格式、投放的国家，以及首次和最近投放时间 | $0.004 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Google 广告透明中心 MCP 专属接入页](https://feedmcp.com/zh/mcp/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看 Nike 最近在 Google 广告透明中心上投了哪些广告，挑展示量最高的 10 条，总结文案套路」
- 「搜一下 Google 广告透明中心里卖露营帐篷的广告，按广告主分组」
- 「这条广告投了多久、投在哪些地方」

## 常见问题

### Google 广告透明中心接口多少钱？

每次 $0.004 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 Google 广告透明中心账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

广告主用 AR 开头的 ID（用广告主搜索找），也可以直接用网站域名；广告用广告链接，或者「AR…/CR…」。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 Google 广告透明中心？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条 Google 广告透明中心内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [指南：跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 API 导出 Meta、Google、LinkedIn 和 TikTok 广告库素材？](https://feedmcp.com/zh/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用一套 API 同时监控竞品在 Meta、Google、TikTok 和 LinkedIn 投的广告？](https://feedmcp.com/zh/answers/track-competitor-ads-meta-google-tiktok-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/google/](https://feedmcp.com/zh/apis/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
