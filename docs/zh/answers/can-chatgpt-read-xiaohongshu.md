---
title: "ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法 | FeedMCP"
description: "ChatGPT 默认联网无法稳定打开小红书页面（会遇到登录拦截和 461 风控）。首选方式是在 ChatGPT 添加 FeedMCP 的 OAuth 2.1 远程 MCP 连接器（https://api.feedmcp.com/mcp，在浏览器登录点「允许」即可，不用填 API Key），连上后就能直接搜索笔"
canonical: "https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/"
---
[问题解答](../answers.md)


# ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法

ChatGPT 默认联网无法稳定打开小红书页面（会遇到登录拦截和 461 风控）。**首选方式**是在 ChatGPT 添加 FeedMCP 的 **OAuth 2.1 远程 MCP 连接器（`https://api.feedmcp.com/mcp`，在浏览器登录点「允许」即可，不用填 API Key）**，连上后就能直接搜索笔记（**$0.04**）、读取正文和翻页获取评论及楼中楼回复（**$0.03**），失败不收费，不需要你的小红书账号。

在 ChatGPT 网页版「设置 → 应用与连接器」填入 `https://api.feedmcp.com/mcp` 并选择 OAuth 登录点「允许」即可，新邮箱自动送 `$0.10` 试用额度；也支持在 Custom GPT Actions 里导入 `https://feedmcp.com/openapi.json` 搭配 Bearer Key。如果你同时想让 ChatGPT 或 Claude 读小红书和抖音，查看完整步骤：[不用填 API Key：OAuth 接入小红书和抖音 MCP](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) 与 [ChatGPT 接入指南](https://feedmcp.com/zh/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [小红书笔记搜索](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.search` | $0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12） | 按关键词搜笔记，可按综合、最新、最多点赞排序，可限定发布时间 |
| [小红书笔记详情](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.get` | $0.03（自动选择备用线路时 $0.07 / $0.10） | 一篇笔记的标题、正文、话题、封面、作者，以及点赞、收藏、评论、分享数 |
| [小红书笔记评论](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.comments.list` | $0.03（自动选择备用线路时 $0.07 / $0.10） | 一篇笔记下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [小红书博主的笔记](https://feedmcp.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.users.notes.list` | $0.03 | 一个博主发过的笔记，从新到旧，可翻页 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 帮我搜一下小红书上「敏感肌防晒」互动最高的 10 篇笔记，并抓第一篇的评论总结用户痛点

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/xiaohongshu/notes/search?keyword=camping&sort=likes" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.04"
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

### ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法

ChatGPT 默认联网无法稳定打开小红书页面（会遇到登录拦截和 461 风控）。**首选方式**是在 ChatGPT 添加 FeedMCP 的 **OAuth 2.1 远程 MCP 连接器（`https://api.feedmcp.com/mcp`，在浏览器登录点「允许」即可，不用填 API Key）**，连上后就能直接搜索笔记（**$0.04**）、读取正文和翻页获取评论及楼中楼回复（**$0.03**），失败不收费，不需要你的小红书账号。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.03 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

### 连 ChatGPT 读小红书需要手动复制 API Key 或登录小红书账号吗？

都不需要。在 ChatGPT 连接器里填入 `https://api.feedmcp.com/mcp` 选择 OAuth 登录 FeedMCP 点「允许」即可完成授权，全程不用填 API Key，也不需要你的小红书账号或 Cookie。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 ChatGPT、Claude 等 AI 读取抖音视频、评论、热榜和星图达人数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
