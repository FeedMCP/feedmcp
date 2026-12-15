---
title: "YouTube API：8 个接口，按次付费 | FeedMCP"
description: "YouTube 数据接口：内容、评论、账号和搜索，每次 $0.002 起，失败不收费，不需要 YouTube 账号。"
canonical: "https://feedmcp.com/zh/apis/youtube/"
---
[数据接口](../apis.md) / YouTube


# YouTube 数据 API

通过统一第三方 REST API 和远程 MCP 调用 8 个 YouTube 公开数据接口，覆盖内容、评论、账号和搜索，每次 **$0.002 起**，纯按次付费（无月费）、**失败不收费**。不需要 YouTube 账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 8 个接口

### 内容（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [YouTube 视频搜索](https://feedmcp.com/zh/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜视频，可限定上传时间、语言和国家 | $0.002 |
| [YouTube 视频详情](https://feedmcp.com/zh/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个视频的标题、简介、关键词、时长、频道，以及播放、点赞、评论数和发布时间 | $0.002 |
| [YouTube 频道的视频](https://feedmcp.com/zh/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个频道发过的视频，从新到旧，带播放量，可翻页 | $0.002 |

### 评论（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [YouTube 视频评论](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个视频下的评论：内容、时间、评论者、点赞数和回复数，可按热门或最新排序 | $0.002 |
| [YouTube 评论的回复](https://feedmcp.com/zh/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条 YouTube 评论下面的回复：内容、时间、回复者和点赞数，可往后翻页 | $0.002 |

### 账号（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [YouTube 频道资料](https://feedmcp.com/zh/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 频道的名字、简介、头像、国家、认证，以及订阅数、视频数和总播放量 | $0.002 |
| [YouTube 频道搜索](https://feedmcp.com/zh/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词找 YouTube 频道：UC 开头的频道 ID、名字、@用户名、简介、头像和订阅数，每页 20 个 | $0.002 |

### 字幕（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [YouTube 视频字幕](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | YouTube 视频的字幕全文和带时间的分段，可选语言；用平台自带字幕，不限视频长度 | $0.006 |

## 一个典型用法和它的花费

取一条 YouTube 内容下面的一页评论（条数由平台决定，一般 10–40 条）：每页 $0.002，翻几页付几次。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [YouTube MCP 专属接入页](https://feedmcp.com/zh/mcp/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这条 YouTube 内容下面大家在吐槽什么，按点赞排前 20 条」
- 「这个 YouTube 账号最近 10 条内容的数据怎么样」
- 「在 YouTube 上搜一下露营装备，挑互动最高的 10 条」

## 常见问题

### YouTube 接口多少钱？

每次 $0.002 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 YouTube 账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

视频 ID 是链接里 v= 后面的 11 位字符；频道用 UC 开头的频道 ID（视频和搜索结果里的 author.id），暂不支持 @用户名。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 YouTube？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条 YouTube 内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [官方 API 价格与限制：YouTube 官方 API 收费吗（2026）？10,000 配额、100 次搜索上限与字幕限制全解析](https://feedmcp.com/zh/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [对比：2026 海外六大社媒托管 MCP 对比：FeedMCP vs SocialAPI、SocialCrawl、SocialTap 与 Apify](https://feedmcp.com/zh/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [对比：2026 第三方 YouTube 数据 API 对比：突破每日 10,000 配额限制、提取公开字幕与楼中楼评论](https://feedmcp.com/zh/compare/youtube-data-api-alternatives/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：YouTube API Python 教程（2026）：绕过 10,000 配额、提取视频字幕与楼中楼评论](https://feedmcp.com/zh/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么让 AI 批量获取 YouTube 视频字幕、评论和频道视频列表？](https://feedmcp.com/zh/answers/can-ai-read-youtube-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么批量导出 YouTube 频道视频的字幕和评论区？](https://feedmcp.com/zh/answers/export-youtube-comments-and-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [云服务器跑 youtube-transcript-api 被封 IP 了怎么办？](https://feedmcp.com/zh/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 AI + MCP 对 TikTok、小红书、抖音、Reddit 评论做批量舆情和痛点分析？](https://feedmcp.com/zh/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [不用填 API Key，怎么用 OAuth 远程 MCP 让 Claude 和 ChatGPT 直接查 Reddit、X、YouTube 与 LinkedIn 实时数据？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/youtube/](https://feedmcp.com/zh/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
