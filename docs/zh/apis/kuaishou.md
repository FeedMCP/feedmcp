---
title: "快手 API：9 个接口，按次付费 | FeedMCP"
description: "快手数据接口：内容、评论、账号、商品、搜索和热榜，每次 $0.003 起，失败不收费，不需要快手账号。"
canonical: "https://feedmcp.com/zh/apis/kuaishou/"
---
[数据接口](../apis.md) / 快手


# 快手数据 API

通过统一第三方 REST API 和远程 MCP 调用 9 个快手公开数据接口，覆盖内容、评论、账号、商品、搜索和热榜，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要快手账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 9 个接口

### 内容（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [快手作品搜索](https://feedmcp.com/zh/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜快手作品，带播放、点赞和评论数 | $0.03 |
| [快手作品详情](https://feedmcp.com/zh/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条作品的文案、封面、时长、作者，以及播放、点赞、评论、分享和收藏数 | $0.003 |
| [快手账号的作品](https://feedmcp.com/zh/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个账号发过的作品，从新到旧，带播放量，可翻页 | $0.03 |

### 评论（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [快手作品评论](https://feedmcp.com/zh/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条作品下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 |
| [快手评论的回复](https://feedmcp.com/zh/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条快手评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 |

### 账号（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [快手账号资料](https://feedmcp.com/zh/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 账号的昵称、快手号、简介、头像、认证，以及粉丝、关注、作品和获赞数 | $0.03 |
| [快手账号搜索](https://feedmcp.com/zh/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词找快手账号：数字用户 ID、昵称、头像、简介、认证，以及粉丝和作品数，每页 20 个 | $0.03 |

### 商品（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [快手带货榜](https://feedmcp.com/zh/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 快手此刻的热销商品榜，一次给整张榜（最多 50 个）：名次、标题、价格、人气值、好评率、店铺 ID 和主图 | $0.003 |

### 热榜（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [快手热榜](https://feedmcp.com/zh/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 快手此刻的热榜词和热度 | $0.003 |

## 一个典型用法和它的花费

取一条快手内容下面的一页评论（条数由平台决定，一般 10–40 条）：每页 $0.003，翻几页付几次。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [快手 MCP 专属接入页](https://feedmcp.com/zh/mcp/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这条快手内容下面大家在吐槽什么，按点赞排前 20 条」
- 「这个快手账号最近 10 条内容的数据怎么样」
- 「快手现在的热榜前 10 是什么」

## 常见问题

### 快手接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要快手账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

作品 ID 是分享链接里 photoId= 后面那串（3x 开头）；账号用数字用户 ID（作品作者里的 id）。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读快手？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条快手内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [指南：每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [MediaCrawler 频繁失效、要扫码登录怎么办？有什么稳定替代方案？](https://feedmcp.com/zh/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/kuaishou/](https://feedmcp.com/zh/apis/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
