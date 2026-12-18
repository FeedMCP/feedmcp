---
title: "wewe-rss / we-mp-rss 经常失效或小号被封，有什么稳定的公众号数据替代方案？ | FeedMCP"
description: "wewe-rss 和 we-mp-rss 依赖个人微信读书/公众平台登录态，容易过期或触发频控。FeedMCP 提供免登录的微信公众号 API 和 MCP：按账号查历史文章列表（wechat_mp.accounts.articles.list）、全文（wechat_mp.articles.get）、阅读点赞（"
canonical: "https://feedmcp.com/zh/answers/wewe-rss-alternative/"
---
[问题解答](../answers.md)


# wewe-rss / we-mp-rss 经常失效或小号被封，有什么稳定的公众号数据替代方案？

`wewe-rss` 和 `we-mp-rss` 依赖个人微信读书/公众平台登录态，容易过期或触发频控。**FeedMCP 提供免登录的微信公众号 API 和 MCP**：按账号查历史文章列表（`wechat_mp.accounts.articles.list`）、全文（`wechat_mp.articles.get`）、阅读点赞（`wechat_mp.articles.stats`）和文章搜索均为 **$0.03/次**，失败不收费。

适合个人知识库同步、AI 每日行业简报和竞品监测，不用自己养号、挂机或续期 Cookie。对比其他方案见 [公众号数据接口对比](https://feedmcp.com/zh/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [微信账号搜索](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat.accounts.search` | $0.03（自动选择备用线路时 $0.05） | 通过微信搜一搜按关键词找公众号、服务号、视频号和小程序：原始 ID、微信号、名字、简介、头像、认证主体和账号类型，可只看其中一类 |
| [公众号历史文章](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_mp.accounts.articles.list` | $0.03（自动选择备用线路时 $0.06） | 一个公众号发过的文章：标题、链接、封面、摘要、发布时间，从新到旧，可翻页 |
| [公众号文章全文](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_mp.articles.get` | $0.03（自动选择备用线路时 $0.05 / $0.06 / $0.08） | 一篇公众号文章的标题、公众号、作者、发布时间、封面、摘要和正文 |
| [公众号文章阅读数和互动](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_mp.articles.stats` | $0.03（自动选择备用线路时 $0.05） | 一篇公众号文章的阅读数、点赞数、在看数、分享数、收藏数和评论数 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 拉取这 3 个行业公众号最近一周发布的新文章标题和摘要，生成一份周报

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/wechat/accounts/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.03"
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

### wewe-rss / we-mp-rss 经常失效或小号被封，有什么稳定的公众号数据替代方案？

`wewe-rss` 和 `we-mp-rss` 依赖个人微信读书/公众平台登录态，容易过期或触发频控。**FeedMCP 提供免登录的微信公众号 API 和 MCP**：按账号查历史文章列表（`wechat_mp.accounts.articles.list`）、全文（`wechat_mp.articles.get`）、阅读点赞（`wechat_mp.articles.stats`）和文章搜索均为 **$0.03/次**，失败不收费。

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
- [MediaCrawler 频繁失效、要扫码登录怎么办？有什么稳定替代方案？](https://feedmcp.com/zh/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/wewe-rss-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
