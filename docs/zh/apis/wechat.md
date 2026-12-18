---
title: "微信搜一搜 API：3 个接口，按次付费 | FeedMCP"
description: "微信搜一搜数据接口：账号、搜索和热榜，每次 $0.03 起，失败不收费，不需要微信搜一搜账号。"
canonical: "https://feedmcp.com/zh/apis/wechat/"
---
[数据接口](../apis.md) / 微信搜一搜


# 微信搜一搜数据 API

通过统一第三方 REST API 和远程 MCP 调用 3 个微信搜一搜公开数据接口，覆盖账号、搜索和热榜，每次 **$0.03 起**，纯按次付费（无月费）、**失败不收费**。不需要微信搜一搜账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 3 个接口

### 账号（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [微信账号搜索](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 通过微信搜一搜按关键词找公众号、服务号、视频号和小程序：原始 ID、微信号、名字、简介、头像、认证主体和账号类型，可只看其中一类 | $0.03（自动选择备用线路时 $0.05） |

### 指数和联想词（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [微信指数](https://feedmcp.com/zh/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个关键词最近 30 天每天的微信指数（微信对这个词在搜索、文章、朋友圈等处热度的综合评分） | $0.22 |
| [微信搜一搜联想词](https://feedmcp.com/zh/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 在微信搜一搜里输入一个词时下拉框给出的联想词，约 10 个，按显示顺序 | $0.22 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [微信搜一搜 MCP 专属接入页](https://feedmcp.com/zh/mcp/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「把这条微信搜一搜内容的数据整理成一张表」
- 「这个微信搜一搜账号最近 10 条内容的数据怎么样」
- 「微信搜一搜现在的热榜前 10 是什么」

## 常见问题

### 微信搜一搜接口多少钱？

每次 $0.03 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要微信搜一搜账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

传关键词即可。搜到的公众号用 gh_ 开头的原始 ID，视频号用 v2_…@finder，小程序用 gh_ 开头的原始 ID。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读微信搜一搜？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条微信搜一搜内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [官方 API 价格与限制：微信公众号官方 API 收费吗（2026）？¥300 认证费、频控与外部文章/阅读数限制全解析](https://feedmcp.com/zh/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [对比：微信公众号数据接口对比：官方 MP API、wewe-rss、新榜与 FeedMCP 怎么选？](https://feedmcp.com/zh/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：微信视频号有 API 吗？用 Python 定期跟踪账号作品、评论与直播回放（2026）](https://feedmcp.com/zh/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：用 Python 自动采集微信公众号历史文章、阅读点赞数与留言](https://feedmcp.com/zh/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：消费品牌声量周报怎么用 API 自动生成？小红书、微博、公众号讨论量 + 微信指数（2026）](https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么让 ChatGPT、Claude 等 AI 读取微信公众号文章全文、阅读点赞数和评论？](https://feedmcp.com/zh/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么批量导出某个微信公众号的历史文章列表和正文？](https://feedmcp.com/zh/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [wewe-rss / we-mp-rss 经常失效或小号被封，有什么稳定的公众号数据替代方案？](https://feedmcp.com/zh/answers/wewe-rss-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 API 查微信指数、微信搜一搜联想词和公众号主体信息？](https://feedmcp.com/zh/answers/wechat-index-and-search-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/wechat/](https://feedmcp.com/zh/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
