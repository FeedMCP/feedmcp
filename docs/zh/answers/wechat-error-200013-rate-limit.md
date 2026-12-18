---
title: "抓取微信公众号遇到错误码 200013（频率限制）怎么办？ | FeedMCP"
description: "微信公众号后台接口报 200013（freq control） 表示你的公众号 Cookie/Token 在短时间内请求文章列表过频，已被微信临时限流（通常要等数小时甚至 24 小时解封）。切换到 FeedMCP 的公众号接口（$0.03/次）无需使用你自己的微信后台账号，并内置幂等键与失败免费机制。"
canonical: "https://feedmcp.com/zh/answers/wechat-error-200013-rate-limit/"
---
[问题解答](../answers.md)


# 抓取微信公众号遇到错误码 200013（频率限制）怎么办？

微信公众号后台接口报 **`200013`（freq control）** 表示你的公众号 Cookie/Token 在短时间内请求文章列表过频，已被微信临时限流（通常要等数小时甚至 24 小时解封）。切换到 **FeedMCP 的公众号接口**（**$0.03/次**）无需使用你自己的微信后台账号，并内置幂等键与失败免费机制。

如果业务上只需定时抓取少量竞品公众号的历史推文和阅读数，直接按次调用 FeedMCP 比维护多账号 Cookie 池省心且稳定得多。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [公众号历史文章](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_mp.accounts.articles.list` | $0.03（自动选择备用线路时 $0.06） | 一个公众号发过的文章：标题、链接、封面、摘要、发布时间，从新到旧，可翻页 |
| [公众号文章全文](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_mp.articles.get` | $0.03（自动选择备用线路时 $0.05 / $0.06 / $0.08） | 一篇公众号文章的标题、公众号、作者、发布时间、封面、摘要和正文 |
| [公众号文章阅读数和互动](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_mp.articles.stats` | $0.03（自动选择备用线路时 $0.05） | 一篇公众号文章的阅读数、点赞数、在看数、分享数、收藏数和评论数 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 用 FeedMCP 查这个公众号最近 10 篇文章，不要经过我的微信后台账号

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/wechat_mp/accounts/articles/list" \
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

### 抓取微信公众号遇到错误码 200013（频率限制）怎么办？

微信公众号后台接口报 **`200013`（freq control）** 表示你的公众号 Cookie/Token 在短时间内请求文章列表过频，已被微信临时限流（通常要等数小时甚至 24 小时解封）。切换到 **FeedMCP 的公众号接口**（**$0.03/次**）无需使用你自己的微信后台账号，并内置幂等键与失败免费机制。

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

网页版: https://feedmcp.com/zh/answers/wechat-error-200013-rate-limit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
