---
title: "抖音接口的 a_bogus、msToken 是什么？sec_uid 怎么获取？ | FeedMCP"
description: "a_bogus 和 msToken 是抖音网页端请求必须携带的动态防爬签名，而 sec_uid 是抖音用户的加密账号 ID（形如 MS4wLjABAAAA...）。使用 FeedMCP 的抖音接口 完全不需要自己生成 a_bogus 或 msToken；找 sec_uid 只需调一次 douyin.users"
canonical: "https://feedmcp.com/zh/answers/douyin-a-bogus-mstoken-sec-uid/"
---
[问题解答](../answers.md)


# 抖音接口的 a_bogus、msToken 是什么？sec_uid 怎么获取？

`a_bogus` 和 `msToken` 是抖音网页端请求必须携带的动态防爬签名，而 `sec_uid` 是抖音用户的加密账号 ID（形如 `MS4wLjABAAAA...`）。使用 **FeedMCP 的抖音接口** 完全不需要自己生成 `a_bogus` 或 `msToken`；找 `sec_uid` 只需调一次 `douyin.users.search`（**$0.002**）即可自动拿到。

拿到 `sec_uid` 后，可直接传给 `douyin.users.get`、`douyin.users.videos.list` 或 `douyin.xingtu.creators.lookup`（全都是 **$0.002/次**），零逆向成本跑通完整抖音数据链路。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [抖音账号搜索](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.users.search` | $0.002 | 按关键词找抖音账号：sec_user_id、昵称、头像，以及粉丝、获赞和作品数，每页 30 个 |
| [抖音账号资料](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.users.get` | $0.002 | 账号的昵称、抖音号、简介、头像、认证，以及粉丝、关注、作品、获赞数 |
| [抖音账号的作品](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.users.videos.list` | $0.002 | 一个账号发过的作品，从新到旧，可翻页 |
| [抖音账号换星图 ID](https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.xingtu.creators.lookup` | $0.002 | 用抖音账号的 sec_user_id（或主页链接）查它在星图上的达人 ID，星图类接口都要这个 ID |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 帮我搜一下这个抖音博主，拿到他的 sec_uid、粉丝数和最近 10 条视频数据

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/douyin/users/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.002"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.002 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 抖音接口的 a_bogus、msToken 是什么？sec_uid 怎么获取？

`a_bogus` 和 `msToken` 是抖音网页端请求必须携带的动态防爬签名，而 `sec_uid` 是抖音用户的加密账号 ID（形如 `MS4wLjABAAAA...`）。使用 **FeedMCP 的抖音接口** 完全不需要自己生成 `a_bogus` 或 `msToken`；找 `sec_uid` 只需调一次 `douyin.users.search`（**$0.002**）即可自动拿到。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.002 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 ChatGPT、Claude 等 AI 读取抖音视频、评论、热榜和星图达人数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么低成本导出抖音视频评论区数据做用户反馈分析？](https://feedmcp.com/zh/answers/export-douyin-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/douyin-a-bogus-mstoken-sec-uid/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
