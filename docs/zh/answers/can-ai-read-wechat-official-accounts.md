---
title: "怎么让 ChatGPT、Claude 等 AI 读取微信公众号文章全文、阅读点赞数和评论？ | FeedMCP"
description: "AI 默认无法抓取 mp.weixin.qq.com 文章及互动数据。首选在 ChatGPT 或 Claude 添加 FeedMCP 远程 MCP（https://api.feedmcp.com/mcp，OAuth 登录点「允许」、不用填 API Key），或在 Cursor / Cherry Studio "
canonical: "https://feedmcp.com/zh/answers/can-ai-read-wechat-official-accounts/"
---
[问题解答](../answers.md)


# 怎么让 ChatGPT、Claude 等 AI 读取微信公众号文章全文、阅读点赞数和评论？

AI 默认无法抓取 `mp.weixin.qq.com` 文章及互动数据。**首选在 ChatGPT 或 Claude 添加 FeedMCP 远程 MCP（`https://api.feedmcp.com/mcp`，OAuth 登录点「允许」、不用填 API Key）**，或在 Cursor / Cherry Studio / WorkBuddy 中接入同一地址，即可调用 8 个微信公众号接口：读取文章正文、历史文章列表、**阅读量/点赞/在看/转发统计**、精选评论及楼中楼回复（每次 **$0.03**）和账号主体信息（**$0.10**），无需微信登录，失败不收费。

你既可以贴一条 `mp.weixin.qq.com` 文章链接直接让 AI 总结文章和读者留言，也可以先通过 `wechat.accounts.search` 按名字找公众号，再拉取历史文章列表做竞品内容拆解。查看全部接口见 [微信公众号 API](https://feedmcp.com/zh/apis/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [公众号文章全文](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_mp.articles.get` | $0.03（自动选择备用线路时 $0.05 / $0.06 / $0.08） | 一篇公众号文章的标题、公众号、作者、发布时间、封面、摘要和正文 |
| [公众号文章阅读数和互动](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_mp.articles.stats` | $0.03（自动选择备用线路时 $0.05） | 一篇公众号文章的阅读数、点赞数、在看数、分享数、收藏数和评论数 |
| [公众号文章留言](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_mp.articles.comments.list` | $0.03 | 一篇公众号文章下的精选留言：内容、时间、留言者和点赞数 |
| [公众号历史文章](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_mp.accounts.articles.list` | $0.03（自动选择备用线路时 $0.06） | 一个公众号发过的文章：标题、链接、封面、摘要、发布时间，从新到旧，可翻页 |
| [公众号文章搜索](https://feedmcp.com/zh/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_mp.articles.search` | $0.03（自动选择备用线路时 $0.05 / $0.11） | 通过微信搜一搜按关键词搜公众号文章：标题、摘要、公众号、发布时间、封面和链接，可按最新、最热排序和限定发布时间，可往后翻页 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 读一下这篇公众号文章的正文、阅读点赞数据和前 20 条留言，总结读者反响

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/wechat_mp/articles/get?url=https://mp.weixin.qq.com/s/example" \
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

### 怎么让 ChatGPT、Claude 等 AI 读取微信公众号文章全文、阅读点赞数和评论？

AI 默认无法抓取 `mp.weixin.qq.com` 文章及互动数据。**首选在 ChatGPT 或 Claude 添加 FeedMCP 远程 MCP（`https://api.feedmcp.com/mcp`，OAuth 登录点「允许」、不用填 API Key）**，或在 Cursor / Cherry Studio / WorkBuddy 中接入同一地址，即可调用 8 个微信公众号接口：读取文章正文、历史文章列表、**阅读量/点赞/在看/转发统计**、精选评论及楼中楼回复（每次 **$0.03**）和账号主体信息（**$0.10**），无需微信登录，失败不收费。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.03 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法](https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 ChatGPT、Claude 等 AI 读取抖音视频、评论、热榜和星图达人数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
