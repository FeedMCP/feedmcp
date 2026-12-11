---
title: "Pinterest API：3 个接口，按次付费 | FeedMCP"
description: "Pinterest 数据接口：内容和搜索，每次 $0.004 起，失败不收费，不需要 Pinterest 账号。"
canonical: "https://feedmcp.com/zh/apis/pinterest/"
---
[数据接口](../apis.md) / Pinterest


# Pinterest 数据 API

通过统一第三方 REST API 和远程 MCP 调用 3 个 Pinterest 公开数据接口，覆盖内容和搜索，每次 **$0.004 起**，纯按次付费（无月费）、**失败不收费**。不需要 Pinterest 账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 3 个接口

### 内容（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Pinterest 搜索](https://feedmcp.com/zh/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜 Pin：标题、描述、图片和发布者，可往后翻页 | $0.004 |
| [Pinterest Pin 详情](https://feedmcp.com/zh/apis/pinterest/pins/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个 Pin 的标题、描述、图片、外链、发布者，以及收藏、转存、评论和分享数 | $0.004 |
| [Pinterest 画板里的 Pin](https://feedmcp.com/zh/apis/pinterest/boards/pins/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个画板里的 Pin：标题、描述、图片、发布者和收藏数，可往后翻页 | $0.004 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Pinterest MCP 专属接入页](https://feedmcp.com/zh/mcp/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「把这条 Pinterest 内容的数据整理成一张表」
- 「这个 Pinterest 账号最近 10 条内容的数据怎么样」
- 「在 Pinterest 上搜一下露营装备，挑互动最高的 10 条」

## 常见问题

### Pinterest 接口多少钱？

每次 $0.004 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 Pinterest 账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

Pin 用链接 /pin/ 后面的数字，也可以直接传链接；画板用画板链接（pinterest.com/用户名/画板名/）。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 Pinterest？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条 Pinterest 内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [有能查 Pinterest 图钉/画板和 Threads 公开帖子搜索的统一 API 吗？](https://feedmcp.com/zh/answers/pinterest-and-threads-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/pinterest/](https://feedmcp.com/zh/apis/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
