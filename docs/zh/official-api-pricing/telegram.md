---
title: "Telegram 官方 API 收费吗（2026）？Bot API、MTProto（api_id）与 Gateway 定价全解析 | FeedMCP"
description: "2026 年 Telegram 官方三套 API 收费详解：Bot API 与 MTProto 免费（$0），仅 Gateway 验证码 $0.01/条与高并发广播收费；对比 FeedMCP 免手机号、免 Bot 监控任意公开频道（$0.002/次）。"
canonical: "https://feedmcp.com/zh/official-api-pricing/telegram/"
---
[官方 API 价格与限制](../official-api-pricing.md) / Telegram


# Telegram 官方 API 收费吗（2026）？Bot API、MTProto（api_id）与 Gateway 定价全解析

**免费（$0）：Telegram 的 Bot API 和 MTProto API（需 `api_id`）均不收取调用费**，Telegram 仅对两项增值服务收费——**Gateway 验证码每成功送达一条 $0.01**，以及开启付费广播的机器人超出每秒 30 条后**每条 0.1 Stars**。但用官方接口监测你不拥有的公开频道并不省心：Bot 只能收到自己已加入频道的推送，而用 MTProto 调 `messages.getHistory` 读历史消息**只能用真实手机号登录的个人账号**（存在异地/高频封号风险）。使用 **FeedMCP** 无需 Telegram 手机号、`api_id` 或维护 Telethon 会话：查询公开频道资料、历史消息列表和单条消息全部 **$0.002/次**；注册送 $0.10 试用额度（可调 50 次），失败不收费。

核对日期：2026-12-09 · FeedMCP 实时价格来自 [prices.json](https://feedmcp.com/prices.json)

## Telegram官方 API 怎么收费？配额与门槛一览

开发者常遇到 Telegram 的三套官方 API，其中两套完全免费，第三套是按条收费的验证码通道：

| 官方 API | 用途 | 费用 | 门槛与速率限制 |
| --- | --- | --- | --- |
| Bot API | 机器人自动回复、向机器人所在群/频道发消息 | **$0（免费）**；开启付费广播超 30 条/秒后收 **0.1 Stars/条** | 通过 `@BotFather` 创建；常规限流单聊约 1 条/秒、群内 20 条/分、全局约 30 条/秒；付费广播需余额 ≥100,000 Stars 且月活 ≥10 万 |
| MTProto API（Telegram API） | 开发完整 Telegram 客户端或模拟用户操作 | **$0（免费）** | 需用带 Telegram 账号的真实手机号在 `my.telegram.org` 申请 `api_id` / `api_hash`（每号限一个） |
| Gateway API | 通过 Telegram 向手机号下发登录验证码 | **$0.01 / 条已送达验证码**（发给自己测试免费） | 专用于验证码投递，不能读取频道内容 |

## 什么时候用官方 API 就够了

- 你在开发交互式 Bot、客服通知机器人，或管理你自己拥有管理员权限的频道和社群（Bot API 完全免费且稳定）。
- 你需要向全球手机号下发低成本登录验证码（Gateway $0.01/条，通常远低于传统国际短信）。

## 官方 API 在哪里会卡住或够不着

- **Bot 无法直接读取外部公开频道历史消息**：Bot 只能接收自己所在群/频道的新消息，且在 MTProto 中 `messages.getHistory` 明确限制仅用户账号可调、Bot 不可调。
- **用个人手机号跑 MTProto / Telethon 容易触发风控封号**：Telegram 官方明确说明非官方客户端登录的账号会受到观察，自动化高频轮询多个频道可能永久封禁该手机号账号。
- **长连接与会话维护成本高**：维护 MTProto 会话文件、断线重连和代理，在 Serverless（如 Cloudflare Workers）或 AI Agent 场景下几乎无法直接跑。

## 同样需求在 FeedMCP 上的实时单价

FeedMCP 提供 3 个无状态 Telegram 公开频道 HTTP/MCP 接口，只需传入频道用户名或消息链接，全部按次收费，失败或频道不存在免费：

| 你的需求 | FeedMCP 接口 | 单价 | 千条 / 常见任务估算 | 失败与空结果规则 |
| --- | --- | --- | --- | --- |
| 拉取公开频道最新/历史消息（含正文、时间、浏览数与图片） | [`telegram.channels.posts.list`](https://feedmcp.com/zh/apis/telegram/channels/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.002** | 约 50 页 ≈ $0.10 / 千条消息 | 失败/超时/404 全部免费 |
| 按消息链接读取单条公开消息详情 | [`telegram.posts.get`](https://feedmcp.com/zh/apis/telegram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.002** | 1,000 条消息 = $2.00 | 失败/超时/404 全部免费 |
| 获取公开频道名称、简介与订阅人数 | [`telegram.channels.get`](https://feedmcp.com/zh/apis/telegram/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.002** | 1,000 个频道 = $2.00 | 失败/超时/404 全部免费 |

## 3 行代码或 MCP 直接调用

注册即送 **$0.10 免费试用额度**（免绑卡，[获取 API Key](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)），也可以直接在 Claude、ChatGPT、Cursor 或 Codex 里连接远程 MCP `https://api.feedmcp.com/mcp`（支持 OAuth 2.1 免 Key 登录）。所有接口均支持 `X-Max-Price` 单次限价、24 小时 `Idempotency-Key` 防重扣和单 Key 预算上限。

### cURL

```bash
curl "https://api.feedmcp.com/v1/telegram/channels/posts/list?id=durov&limit=20" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.002"
```

### 在 AI（MCP）里直接问

> 拉取公开 Telegram 频道 @durov 最近 20 条消息，按阅读量排序并总结核心动态

## 为什么用 FeedMCP 替代自建或高门槛官方 API

- **失败、超时、404 全部不收费**：不像部分第三方 API 在平台失败或超时后照常扣费，FeedMCP 每次返回都标明 `charged` 字段。
- **无月费、余额永不过期**：按次付费，无需 $200/月固定订阅或企业年框合同，注册即送 $0.10 试用。
- **21 个平台同一套 JSON 结构**：一次接入同时覆盖海内外社媒、广告库与字幕，极省大模型上下文 Token。
- **三层防刷爆护栏**：单 Key 花费上限 + `X-Max-Price` 单次封顶 + 24 小时 `Idempotency-Key` 幂等重放免费。

## 常见问题

### Telegram 官方 API 免费吗？

免费。Bot API 和 MTProto API 都是 $0，只有 Gateway 验证码（$0.01/条）和超大机器人超过 30 条/秒的付费广播（0.1 Stars/条）收费。

### 不绑自己手机号、不写 Telethon，怎么用 API 监控几十个 Telegram 公开频道？

直接调 FeedMCP 的 `telegram.channels.posts.list`（$0.002/次），传入公开频道用户名即可拿到结构化消息列表与浏览数，支持 REST API 和远程 MCP。

### FeedMCP 能读取私密群组或加密私聊吗？

不能。FeedMCP 只读取公开可访问的 Telegram 频道内容，不涉及私密群组或个人聊天。

### 如果频道不存在或变成私密频道，会扣费吗？

不会。返回 `not_found`（`charged: false`），不扣一分钱。

## 官方参考来源

本页关于Telegram官方规则的说明核对于 2026-12-09，原始文档见：

- [Telegram 官方：Bot API 常见问题与速率/付费广播说明](https://core.telegram.org/bots/faq)
- [Telegram 官方：申请 MTProto api_id 说明](https://core.telegram.org/api/obtaining_api_id)
- [Telegram Gateway 验证码定价（$0.01/条）](https://core.telegram.org/gateway)
- [Telegram MTProto：messages.getHistory 仅限用户说明](https://core.telegram.org/method/messages.getHistory)

## 更多关于 Telegram

- [Telegram 全部 3 个接口与文档](https://feedmcp.com/zh/apis/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Telegram MCP 接入指南](https://feedmcp.com/zh/mcp/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [免 MTProto 监控公开频道问答](https://feedmcp.com/zh/answers/telegram-public-channel-monitoring-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

## 其他平台官方 API 价格与限制

- [YouTube 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [TikTok 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Instagram 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [X（Twitter） 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Reddit 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [微信公众号 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [小红书 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

---

网页版: https://feedmcp.com/zh/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing
