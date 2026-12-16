---
title: "Instagram API：9 个接口，按次付费 | FeedMCP"
description: "Instagram 数据接口：内容、评论、账号和搜索，每次 $0.003 起，失败不收费，不需要 Instagram 账号。"
canonical: "https://feedmcp.com/zh/apis/instagram/"
---
[数据接口](../apis.md) / Instagram


# Instagram 数据 API

通过统一第三方 REST API 和远程 MCP 调用 9 个 Instagram 公开数据接口，覆盖内容、评论、账号和搜索，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要 Instagram 账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 9 个接口

### 内容（4）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Instagram 账号的帖子](https://feedmcp.com/zh/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个账号发过的帖子和 Reels，从新到旧，可翻页 | $0.006 |
| [Instagram 帖子详情](https://feedmcp.com/zh/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个帖子或 Reel 的文案、封面、作者，以及点赞、评论、转发和播放数 | $0.006 |
| [Instagram 话题下的帖子](https://feedmcp.com/zh/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个话题标签下的热门或最新帖子，可翻页 | $0.006 |
| [Instagram Reels 搜索](https://feedmcp.com/zh/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜 Reels 短视频，带播放、点赞、评论和分享数 | $0.006 |

### 评论（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Instagram 帖子评论](https://feedmcp.com/zh/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个帖子下的评论：内容、时间、评论者、点赞数和回复数，可按最新或热门排序 | $0.006 |
| [Instagram 评论的回复](https://feedmcp.com/zh/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条 Instagram 评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.006 |

### 账号（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Instagram 账号资料](https://feedmcp.com/zh/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 账号的名字、用户名、简介、头像、外链、认证，以及粉丝和关注数 | $0.003 |
| [Instagram 账号搜索](https://feedmcp.com/zh/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词找 Instagram 账号：用户名、名字、头像、认证和是否私密，一次约 50 个，没有下一页 | $0.006 |

### 字幕（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Instagram 视频字幕](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | Instagram Reel 或视频帖说了什么：全文和带时间的分段；AI 转写，只做 2 分钟以内的视频 | $0.006 |

## 一个典型用法和它的花费

取一条 Instagram 内容下面的一页评论（条数由平台决定，一般 10–40 条）：每页 $0.006，翻几页付几次。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Instagram MCP 专属接入页](https://feedmcp.com/zh/mcp/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这条 Instagram 内容下面大家在吐槽什么，按点赞排前 20 条」
- 「这个 Instagram 账号最近 10 条内容的数据怎么样」
- 「在 Instagram 上搜一下露营装备，挑互动最高的 10 条」

## 常见问题

### Instagram 接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 Instagram 账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

帖子用链接 /p/ 或 /reel/ 后面的短码，也可以直接传链接；账号用用户名（不带 @）。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 Instagram？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条 Instagram 内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [官方 API 价格与限制：Instagram 官方 API 收费吗（2026）？Graph API 限流与 30 标签上限详解](https://feedmcp.com/zh/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [对比：2026 海外六大社媒托管 MCP 对比：FeedMCP vs SocialAPI、SocialCrawl、SocialTap 与 Apify](https://feedmcp.com/zh/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [对比：2026 免授权公开 Instagram 数据 API 对比：Reels 关键词搜索、Hashtag、主页与二级评论](https://feedmcp.com/zh/compare/instagram-public-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [不需要 Instagram 账号登录，怎么让 AI 读取 Instagram 帖子、Reels 和评论？](https://feedmcp.com/zh/answers/can-ai-read-instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么导出 Instagram 公开账号的历史帖子和评论数据？](https://feedmcp.com/zh/answers/export-instagram-posts-and-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [Instagram 网页版强制登录、官方 Graph API 限制太多，怎么获取公开帖子和 Reels？](https://feedmcp.com/zh/answers/instagram-login-required-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [云服务器跑 youtube-transcript-api 被封 IP 了怎么办？](https://feedmcp.com/zh/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [不用填 API Key，怎么用 OAuth 远程 MCP 让 Claude 和 ChatGPT 直接查 Reddit、X、YouTube 与 LinkedIn 实时数据？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/instagram/](https://feedmcp.com/zh/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
