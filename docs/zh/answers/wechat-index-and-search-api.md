---
title: "怎么用 API 查微信指数、微信搜一搜联想词和公众号主体信息？ | FeedMCP"
description: "FeedMCP 提供微信生态商业洞察接口：wechat.index.history（微信指数趋势，$0.22）、wechat.keywords.related（搜一搜下拉联想词，$0.22）、wechat.accounts.search（搜索公众号/服务号/视频号/小程序，$0.03）以及 wechat_mp"
canonical: "https://feedmcp.com/zh/answers/wechat-index-and-search-api/"
---
[问题解答](../answers.md)


# 怎么用 API 查微信指数、微信搜一搜联想词和公众号主体信息？

FeedMCP 提供微信生态商业洞察接口：`wechat.index.history`（微信指数趋势，**$0.22**）、`wechat.keywords.related`（搜一搜下拉联想词，**$0.22**）、`wechat.accounts.search`（搜索公众号/服务号/视频号/小程序，**$0.03**）以及 `wechat_mp.accounts.owner.get`（公众号认证主体，**$0.22**）。

常用于品牌声量评估、微信搜一搜 SEO 拓词以及识别竞品矩阵号背后的注册主体公司。详见 [微信搜一搜 API](https://feedmcp.com/zh/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) 和 [微信公众号 API](https://feedmcp.com/zh/apis/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [微信指数](https://feedmcp.com/zh/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat.index.history` | $0.22 | 一个关键词最近 30 天每天的微信指数（微信对这个词在搜索、文章、朋友圈等处热度的综合评分） |
| [微信搜一搜联想词](https://feedmcp.com/zh/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat.keywords.related` | $0.22 | 在微信搜一搜里输入一个词时下拉框给出的联想词，约 10 个，按显示顺序 |
| [微信账号搜索](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat.accounts.search` | $0.03（自动选择备用线路时 $0.05） | 通过微信搜一搜按关键词找公众号、服务号、视频号和小程序：原始 ID、微信号、名字、简介、头像、认证主体和账号类型，可只看其中一类 |
| [公众号主体信息](https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_mp.accounts.owner.get` | $0.22 | 一个公众号的注册主体：公司名、主体类型、注册国家、认证状态和日期、注册时间，以及授权的第三方服务 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 帮我查一下这个关键词的微信搜一搜联想词，顺便查下这个公众号的认证主体公司是谁

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/wechat/index/history" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.22"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.03 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 怎么用 API 查微信指数、微信搜一搜联想词和公众号主体信息？

FeedMCP 提供微信生态商业洞察接口：`wechat.index.history`（微信指数趋势，**$0.22**）、`wechat.keywords.related`（搜一搜下拉联想词，**$0.22**）、`wechat.accounts.search`（搜索公众号/服务号/视频号/小程序，**$0.03**）以及 `wechat_mp.accounts.owner.get`（公众号认证主体，**$0.22**）。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.03 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 ChatGPT、Claude 等 AI 读取微信公众号文章全文、阅读点赞数和评论？](https://feedmcp.com/zh/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么批量导出某个微信公众号的历史文章列表和正文？](https://feedmcp.com/zh/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [有能查微信公众号文章阅读数、点赞、在看和转发数的 API 吗？](https://feedmcp.com/zh/answers/get-wechat-article-reads-likes-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [wewe-rss / we-mp-rss 经常失效或小号被封，有什么稳定的公众号数据替代方案？](https://feedmcp.com/zh/answers/wewe-rss-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/wechat-index-and-search-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
