---
title: "微博 API：8 个接口，按次付费 | FeedMCP"
description: "微博数据接口：内容、评论、账号、搜索和热榜，每次 $0.002 起，失败不收费，不需要微博账号。"
canonical: "https://feedmcp.com/zh/apis/weibo/"
---
[数据接口](../apis.md) / 微博


# 微博数据 API

8 个微博接口：内容、评论、账号、搜索和热榜，每次 $0.002 起，按次付费，失败不收费。不需要微博账号。

## 8 个接口

### 内容（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [单条微博](https://feedmcp.com/zh/apis/weibo/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条微博的全文、发布时间、作者，以及转发、评论、点赞数 | $0.002 |
| [微博用户发的微博](https://feedmcp.com/zh/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个用户发过的微博，从新到旧，可翻页 | $0.002 |
| [微博实时搜索](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜最新的微博，可翻页 | $0.003 |

### 评论（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [微博评论](https://feedmcp.com/zh/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条微博下的评论：内容、时间、评论者、点赞数，可翻页 | $0.002 |
| [微博评论的回复](https://feedmcp.com/zh/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条微博评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.002 |

### 账号（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [微博用户资料](https://feedmcp.com/zh/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 用户的昵称、简介、头像、认证，以及粉丝、关注、微博数 | $0.002 |
| [微博账号搜索](https://feedmcp.com/zh/apis/weibo/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词找微博账号：UID、昵称、头像、主页链接和粉丝数，每页 20 个 | $0.002 |

### 热榜（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [微博热搜榜](https://feedmcp.com/zh/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 微博热搜榜此刻的前 50 条：排名、热度和标签，可按实时、社会、文娱、科技、生活、体育、游戏分类看 | $0.002 |

## 一个典型用法和它的花费

取一条微博内容下面的前 100 条评论：每页 20 条，翻 5 页，5 × $0.002 = **$0.01**。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [微博 MCP 专属接入页](https://feedmcp.com/zh/mcp/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这条微博内容下面大家在吐槽什么，按点赞排前 20 条」
- 「这个微博账号最近 10 条内容的数据怎么样」
- 「微博现在的热榜前 10 是什么」

## 常见问题

### 微博接口多少钱？

每次 $0.002 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要微博账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

微博 ID 是微博链接里的数字或字母串；用户 ID 是主页链接 /u/ 后面的数字。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读微博？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条微博内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [TikHub 有远程 MCP 服务吗？怎么让 Claude 或 Cursor 用统一格式调用抖音、小红书和 X 接口？](https://feedmcp.com/zh/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么让 AI 同时读取知乎问答、热榜和微博热搜、评论？](https://feedmcp.com/zh/answers/can-ai-read-zhihu-and-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [MediaCrawler 频繁失效、要扫码登录怎么办？有什么稳定替代方案？](https://feedmcp.com/zh/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [微博爬虫 Cookie（SUB）老是过期、搜不到实时内容怎么办？](https://feedmcp.com/zh/answers/weibo-cookie-expired-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/weibo/](https://feedmcp.com/zh/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
