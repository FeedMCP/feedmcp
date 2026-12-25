---
title: "微信视频号数据 API（2026 第三方）：账号作品、评论与直播回放列表 | FeedMCP"
description: "定期跟踪微信视频号公开数据的第三方 API（7 个接口）：按账号分页拉作品列表、按关键词搜索视频、查视频详情与评论（$0.03）、评论回复（$0.025）及直播回放列表（$0.09），支持 REST 与 MCP，失败不收费。"
canonical: "https://feedmcp.com/zh/apis/wechat_channels/"
---
[数据接口](../apis.md) / 视频号


# 视频号数据 API

通过统一第三方 REST API 和远程 MCP 调用 7 个视频号公开数据接口，覆盖内容、评论、账号和搜索，每次 **$0.025 起**，纯按次付费（无月费）、**失败不收费**。不需要视频号账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 7 个接口

### 内容（4）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [视频号账号的作品](https://feedmcp.com/zh/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个视频号发过的作品，从新到旧，带点赞、收藏、转发和评论数，可翻页 | $0.03 |
| [视频号作品详情](https://feedmcp.com/zh/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条作品的文案、封面、时长、作者，以及点赞、收藏、转发和评论数 | $0.03 |
| [视频号视频搜索](https://feedmcp.com/zh/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 通过微信搜一搜按关键词搜视频号视频：文案、作者、发布时间、时长、封面，可按最新、最热、发布时间和时长筛选，可往后翻页 | $0.03（自动选择备用线路时 $0.11） |
| [视频号直播回放](https://feedmcp.com/zh/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个视频号的直播回放：标题、开播时间、时长、封面，以及点赞、评论、转发和收藏数，可往后翻页 | $0.09 |

### 评论（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [视频号作品评论](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条作品下的评论：内容、时间、评论者、地区和点赞数，可翻页 | $0.03 |
| [视频号评论的回复](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条视频号评论下面的回复：内容、时间、回复者和点赞数，可往后翻页 | $0.025 |

### 账号（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [视频号账号资料](https://feedmcp.com/zh/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 视频号的名字、简介、头像、地区、认证和作品数 | $0.03 |

## 一个典型用法和它的花费

取一条视频号内容下面的一页评论（条数由平台决定，一般 10–40 条）：每页 $0.03，翻几页付几次。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [视频号 MCP 专属接入页](https://feedmcp.com/zh/mcp/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这条视频号内容下面大家在吐槽什么，按点赞排前 20 条」
- 「这个视频号账号最近 10 条内容的数据怎么样」
- 「在视频号上搜一下露营装备，挑互动最高的 10 条」

## 常见问题

### 视频号接口多少钱？

每次 $0.025 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要视频号账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

账号用 v2_ 开头、@finder 结尾的视频号 ID；作品用纯数字的作品 ID（账号作品列表里的 id），或视频搜索结果里的 id（export/ 开头）。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读视频号？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条视频号内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [指南：微信视频号有 API 吗？用 Python 定期跟踪账号作品、评论与直播回放（2026）](https://feedmcp.com/zh/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [有能读取微信视频号作品、评论和直播回放的 API 或 MCP 吗？](https://feedmcp.com/zh/answers/can-ai-read-wechat-channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/wechat_channels/](https://feedmcp.com/zh/apis/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
