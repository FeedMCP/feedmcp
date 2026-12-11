---
title: "Threads API：5 个接口，按次付费 | FeedMCP"
description: "Threads 数据接口：内容、评论、账号和搜索，每次 $0.003 起，失败不收费，不需要 Threads 账号。"
canonical: "https://feedmcp.com/zh/apis/threads/"
---
[数据接口](../apis.md) / Threads


# Threads 数据 API

通过统一第三方 REST API 和远程 MCP 调用 5 个 Threads 公开数据接口，覆盖内容、评论、账号和搜索，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要 Threads 账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 5 个接口

### 内容（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Threads 帖子搜索](https://feedmcp.com/zh/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜帖子，带点赞、回复、转发和引用数 | $0.003 |
| [Threads 帖子详情](https://feedmcp.com/zh/apis/threads/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条帖子的正文、图片、作者，以及点赞、回复、转发和引用数 | $0.003 |
| [Threads 账号的帖子](https://feedmcp.com/zh/apis/threads/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个账号最近发的帖子（一次给全，通常 15–30 条），带点赞、回复、转发和引用数 | $0.004 |

### 评论（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Threads 帖子的回复](https://feedmcp.com/zh/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条帖子下的第一批回复：内容、时间、回复者和点赞数 | $0.003 |

### 账号（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Threads 账号资料](https://feedmcp.com/zh/apis/threads/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 账号的名字、用户名、简介、头像、认证和粉丝数 | $0.003 |

## 一个典型用法和它的花费

取一条 Threads 内容下面的一页评论（条数由平台决定，一般 10–40 条）：每页 $0.003，翻几页付几次。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Threads MCP 专属接入页](https://feedmcp.com/zh/mcp/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这条 Threads 内容下面大家在吐槽什么，按点赞排前 20 条」
- 「这个 Threads 账号最近 10 条内容的数据怎么样」
- 「在 Threads 上搜一下露营装备，挑互动最高的 10 条」

## 常见问题

### Threads 接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 Threads 账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

帖子用链接（threads.com/@用户名/post/短码），也可以只传短码；账号用用户名（不带 @）。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 Threads？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条 Threads 内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [有能查 Pinterest 图钉/画板和 Threads 公开帖子搜索的统一 API 吗？](https://feedmcp.com/zh/answers/pinterest-and-threads-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/threads/](https://feedmcp.com/zh/apis/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
