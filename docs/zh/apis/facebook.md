---
title: "Facebook API：5 个接口，按次付费 | FeedMCP"
description: "Facebook 数据接口：内容、评论和账号，每次 $0.006 起，失败不收费，不需要 Facebook 账号。"
canonical: "https://feedmcp.com/zh/apis/facebook/"
---
[数据接口](../apis.md) / Facebook


# Facebook 数据 API

通过统一第三方 REST API 和远程 MCP 调用 5 个 Facebook 公开数据接口，覆盖内容、评论和账号，每次 **$0.006 起**，纯按次付费（无月费）、**失败不收费**。不需要 Facebook 账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 5 个接口

### 内容（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Facebook 主页的帖子](https://feedmcp.com/zh/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 公开主页发的帖子：正文、时间、表情回应、评论、分享和播放数，每页 3 条，可往后翻页 | $0.006 |
| [Facebook 帖子详情](https://feedmcp.com/zh/apis/facebook/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条公开帖子的正文、图片、作者、时间，以及表情回应、评论、分享和播放数 | $0.006 |

### 评论（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Facebook 帖子的评论](https://feedmcp.com/zh/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条公开帖子下的评论：内容、时间、评论者、表情回应和回复数，每页 10 条 | $0.006 |

### 账号（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Facebook 公开主页](https://feedmcp.com/zh/apis/facebook/pages/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 公开主页的名字、头像、简介、类别、官网、粉丝数和点赞数 | $0.006 |

### 字幕（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Facebook 视频字幕](https://feedmcp.com/zh/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | Facebook 视频帖或 Reel 说了什么，全文；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） | $0.006 |

## 一个典型用法和它的花费

取一条 Facebook 内容下面的一页评论（条数由平台决定，一般 10–40 条）：每页 $0.006，翻几页付几次。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Facebook MCP 专属接入页](https://feedmcp.com/zh/mcp/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这条 Facebook 内容下面大家在吐槽什么，按点赞排前 20 条」
- 「这个 Facebook 账号最近 10 条内容的数据怎么样」
- 「这个 Facebook 账号最近一周发了什么，挑浏览最多的 3 条」

## 常见问题

### Facebook 接口多少钱？

每次 $0.006 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 Facebook 账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

公开主页用 facebook.com/ 后面的名字或数字 ID，也可以直接传主页链接；帖子用帖子链接。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 Facebook？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条 Facebook 内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/facebook/](https://feedmcp.com/zh/apis/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
