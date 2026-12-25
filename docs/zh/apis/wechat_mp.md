---
title: "微信公众号数据 API（2026 第三方）：关键词搜文章、正文、阅读数与精选留言 | FeedMCP"
description: "免微信登录的第三方微信公众号 API（8 个接口，$0.03/次起）：按关键词搜公众号文章、提取正文全文、查阅读/点赞/在看/转发数、分页读精选留言与回复、历史文章列表与主体信息，失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/wechat_mp/"
---
[数据接口](../apis.md) / 微信公众号


# 微信公众号数据 API

通过统一第三方 REST API 和远程 MCP 调用 8 个微信公众号公开数据接口，覆盖内容、评论、账号和搜索，每次 **$0.03 起**，纯按次付费（无月费）、**失败不收费**。不需要微信公众号账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 8 个接口

### 内容（4）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [公众号文章全文](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一篇公众号文章的标题、公众号、作者、发布时间、封面、摘要和正文 | $0.03（自动选择备用线路时 $0.05 / $0.06 / $0.08） |
| [公众号文章阅读数和互动](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一篇公众号文章的阅读数、点赞数、在看数、分享数、收藏数和评论数 | $0.03（自动选择备用线路时 $0.05） |
| [公众号历史文章](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个公众号发过的文章：标题、链接、封面、摘要、发布时间，从新到旧，可翻页 | $0.03（自动选择备用线路时 $0.06） |
| [公众号文章搜索](https://feedmcp.com/zh/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 通过微信搜一搜按关键词搜公众号文章：标题、摘要、公众号、发布时间、封面和链接，可按最新、最热排序和限定发布时间，可往后翻页 | $0.03（自动选择备用线路时 $0.11） |

### 评论（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [公众号文章留言](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一篇公众号文章下的精选留言：内容、时间、留言者和点赞数 | $0.03 |
| [公众号留言的回复](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 公众号文章里一条留言下面的回复（包括作者回复）：内容、时间和回复者 | $0.03 |

### 账号（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [公众号资料](https://feedmcp.com/zh/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 公众号的名称、简介、头像和认证主体 | $0.03 |
| [公众号主体信息](https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个公众号的注册主体：公司名、主体类型、注册国家、认证状态和日期、注册时间，以及授权的第三方服务 | $0.22 |

## 一个典型用法和它的花费

取一条微信公众号内容下面的一页评论（条数由平台决定，一般 10–40 条）：每页 $0.03，翻几页付几次。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [微信公众号 MCP 专属接入页](https://feedmcp.com/zh/mcp/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这条微信公众号内容下面大家在吐槽什么，按点赞排前 20 条」
- 「这个微信公众号账号最近 10 条内容的数据怎么样」
- 「在微信公众号上搜一下露营装备，挑互动最高的 10 条」

## 常见问题

### 微信公众号接口多少钱？

每次 $0.03 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要微信公众号账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

文章用 mp.weixin.qq.com 的文章链接；公众号用 gh_ 开头的原始 ID 或微信号。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读微信公众号？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条微信公众号内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [官方 API 价格与限制：微信公众号官方 API 收费吗（2026）？¥300 认证费、频控与外部文章/阅读数限制全解析](https://feedmcp.com/zh/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [对比：微信公众号数据接口对比：官方 MP API、wewe-rss、新榜与 FeedMCP 怎么选？](https://feedmcp.com/zh/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：用 Python 自动采集微信公众号历史文章、阅读点赞数与留言](https://feedmcp.com/zh/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：消费品牌声量周报怎么用 API 自动生成？小红书、微博、公众号讨论量 + 微信指数（2026）](https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么让 ChatGPT、Claude 等 AI 读取微信公众号文章全文、阅读点赞数和评论？](https://feedmcp.com/zh/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么批量导出某个微信公众号的历史文章列表和正文？](https://feedmcp.com/zh/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [有能查微信公众号文章阅读数、点赞、在看和转发数的 API 吗？](https://feedmcp.com/zh/answers/get-wechat-article-reads-likes-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [wewe-rss / we-mp-rss 经常失效或小号被封，有什么稳定的公众号数据替代方案？](https://feedmcp.com/zh/answers/wewe-rss-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/wechat_mp/](https://feedmcp.com/zh/apis/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
