---
title: "B站（Bilibili）数据 API（2026 第三方免爬虫）：关键词搜视频、播放投币收藏与评论 | FeedMCP"
description: "免 WBI 签名、免 412 风控的第三方 B站 API（8 个接口）：关键词搜视频（$0.003）、按 BV 号查播放/投币/收藏详情、分页评论与楼中楼回复、UP 主作品列表与 B站热搜榜（$0.003），失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/bilibili/"
---
[数据接口](../apis.md) / B 站


# B 站数据 API

通过统一第三方 REST API 和远程 MCP 调用 8 个 B 站公开数据接口，覆盖内容、评论、账号、搜索和热榜，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要 B 站账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 8 个接口

### 内容（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [B 站视频详情](https://feedmcp.com/zh/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个视频的标题、简介、封面、时长、UP 主，以及播放、点赞、投币、收藏、弹幕、评论数 | $0.003 |
| [B 站 UP 主的视频](https://feedmcp.com/zh/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个 UP 主发过的视频，从新到旧，可翻页 | $0.003 |
| [B 站视频搜索](https://feedmcp.com/zh/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜视频，可按综合、最多播放、最新发布排序 | $0.003 |

### 评论（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [B 站视频评论](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 |
| [B 站评论的回复](https://feedmcp.com/zh/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条 B 站评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 |

### 账号（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [B 站 UP 主资料](https://feedmcp.com/zh/apis/bilibili/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | UP 主的昵称、签名、头像、认证和等级 | $0.003 |
| [B 站账号搜索](https://feedmcp.com/zh/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词找 B 站账号：UID、昵称、头像和粉丝数，每页 20 个 | $0.003 |

### 热榜（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [B 站热搜](https://feedmcp.com/zh/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | B 站此刻的热门搜索词 | $0.003 |

## 一个典型用法和它的花费

取一条 B 站内容下面的一页评论（条数由平台决定，一般 10–40 条）：每页 $0.003，翻几页付几次。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [B 站 MCP 专属接入页](https://feedmcp.com/zh/mcp/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这条 B 站内容下面大家在吐槽什么，按点赞排前 20 条」
- 「这个 B 站账号最近 10 条内容的数据怎么样」
- 「B 站现在的热榜前 10 是什么」

## 常见问题

### B 站接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 B 站账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

视频用 BV 号（BV 开头）；用户用 UID（空间链接 space.bilibili.com/ 后面的数字）。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 B 站？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条 B 站内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [指南：B 站有 API 吗？用 Python 搜视频、拉播放投币收藏与导出评论 CSV（2026）](https://feedmcp.com/zh/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么让 AI 读取 B站视频信息、评论、UP 主作品和热门榜？](https://feedmcp.com/zh/answers/can-ai-read-bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么批量导出 B 站视频评论区和楼中楼回复？](https://feedmcp.com/zh/answers/export-bilibili-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [MediaCrawler 频繁失效、要扫码登录怎么办？有什么稳定替代方案？](https://feedmcp.com/zh/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [调 B 站接口报 -412 或 -352 风控怎么解决？](https://feedmcp.com/zh/answers/bilibili-error-412-and-352/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/bilibili/](https://feedmcp.com/zh/apis/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
