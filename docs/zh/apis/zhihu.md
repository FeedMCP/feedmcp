---
title: "知乎数据 API（2026 第三方）：关键词搜问题回答、全文、评论与知乎热榜 | FeedMCP"
description: "免登录调用 10 个知乎公开数据接口（全接口 $0.003/次）：按关键词搜索问题和回答、读取回答全文、分页采集一级评论与回复、问题回答列表及知乎热榜，失败不收费，注册送 $0.10（可调 33 次）。"
canonical: "https://feedmcp.com/zh/apis/zhihu/"
---
[数据接口](../apis.md) / 知乎


# 知乎数据 API

通过统一第三方 REST API 和远程 MCP 调用 10 个知乎公开数据接口，覆盖内容、评论、账号、搜索和热榜，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要知乎账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 10 个接口

### 内容（5）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [知乎内容搜索](https://feedmcp.com/zh/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜知乎的回答和文章，带赞同和评论数 | $0.003 |
| [知乎问题详情](https://feedmcp.com/zh/apis/zhihu/questions/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个问题的标题、描述、话题，以及回答数、关注数、浏览量和评论数 | $0.003 |
| [知乎问题下的回答](https://feedmcp.com/zh/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个问题下的回答：全文、作者、赞同、评论和收藏数，可按默认或时间排序 | $0.003 |
| [知乎回答详情](https://feedmcp.com/zh/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个回答的全文、作者、所属问题、发布和更新时间 | $0.003 |
| [知乎用户的回答](https://feedmcp.com/zh/apis/zhihu/users/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个用户写过的回答，从新到旧，带赞同和评论数，可翻页 | $0.003 |

### 评论（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [知乎回答的评论](https://feedmcp.com/zh/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个回答下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 |
| [知乎评论的回复](https://feedmcp.com/zh/apis/zhihu/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条知乎评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 |

### 账号（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [知乎用户资料](https://feedmcp.com/zh/apis/zhihu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 用户的名字、一句话介绍、头像、认证，以及粉丝、回答、文章数和获赞数 | $0.003 |
| [知乎账号搜索](https://feedmcp.com/zh/apis/zhihu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词找知乎账号：用户 ID、名字、一句话介绍、头像，以及关注者、获赞、回答和文章数，每页 20 个 | $0.003 |

### 热榜（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [知乎热榜](https://feedmcp.com/zh/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 知乎此刻的热榜问题和热度 | $0.003 |

## 一个典型用法和它的花费

取一条知乎内容下面的前 100 条评论：每页 20 条，翻 5 页，5 × $0.003 = **$0.015**。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [知乎 MCP 专属接入页](https://feedmcp.com/zh/mcp/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这条知乎内容下面大家在吐槽什么，按点赞排前 20 条」
- 「这个知乎账号最近 10 条内容的数据怎么样」
- 「知乎现在的热榜前 10 是什么」

## 常见问题

### 知乎接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要知乎账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

问题 ID 是链接 /question/ 后面的数字，回答 ID 是 /answer/ 后面的数字；用户用主页链接 /people/ 后面那一串。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读知乎？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条知乎内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [指南：知乎有 API 吗？用 Python 搜问题回答、读回答全文与采集评论（2026）](https://feedmcp.com/zh/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么让 AI 同时读取知乎问答、热榜和微博热搜、评论？](https://feedmcp.com/zh/answers/can-ai-read-zhihu-and-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么批量导出知乎某个问题下的高赞回答和评论？](https://feedmcp.com/zh/answers/export-zhihu-answers-and-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [MediaCrawler 频繁失效、要扫码登录怎么办？有什么稳定替代方案？](https://feedmcp.com/zh/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/zhihu/](https://feedmcp.com/zh/apis/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
