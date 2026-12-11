---
title: "Telegram API：3 个接口，按次付费 | FeedMCP"
description: "Telegram 数据接口：内容和账号，每次 $0.002 起，失败不收费，不需要 Telegram 账号。"
canonical: "https://feedmcp.com/zh/apis/telegram/"
---
[数据接口](../apis.md) / Telegram


# Telegram 数据 API

通过统一第三方 REST API 和远程 MCP 调用 3 个 Telegram 公开数据接口，覆盖内容和账号，每次 **$0.002 起**，纯按次付费（无月费）、**失败不收费**。不需要 Telegram 账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 3 个接口

### 内容（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Telegram 频道消息](https://feedmcp.com/zh/apis/telegram/channels/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 公开频道的消息，从新到旧，带浏览量和表情回应数，可往前翻页 | $0.002 |
| [Telegram 单条消息](https://feedmcp.com/zh/apis/telegram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 公开频道里的一条消息：正文、图片或视频、浏览量和表情回应 | $0.002 |

### 账号（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Telegram 频道资料](https://feedmcp.com/zh/apis/telegram/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 公开频道的名字、简介、头像、认证，以及订阅数和图片、视频、链接数 | $0.002 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Telegram MCP 专属接入页](https://feedmcp.com/zh/mcp/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「把这条 Telegram 内容的数据整理成一张表」
- 「这个 Telegram 账号最近 10 条内容的数据怎么样」
- 「这个 Telegram 账号最近一周发了什么，挑浏览最多的 3 条」

## 常见问题

### Telegram 接口多少钱？

每次 $0.002 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 Telegram 账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

只支持公开频道：频道用 t.me/ 后面的用户名，消息用频道名加 t.me/频道名/ 后面的数字。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 Telegram？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条 Telegram 内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [官方 API 价格与限制：Telegram 官方 API 收费吗（2026）？Bot API、MTProto（api_id）与 Gateway 定价全解析](https://feedmcp.com/zh/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么不用写 Telegram Bot / MTProto 客户端，直接用 API 监控公开频道消息？](https://feedmcp.com/zh/answers/telegram-public-channel-monitoring-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/telegram/](https://feedmcp.com/zh/apis/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
