---
title: "怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？ | FeedMCP"
description: "在 Claude 网页版/桌面版（免费版即可） 添加远程连接器 https://api.feedmcp.com/mcp 并通过 OAuth 2.1 登录点「允许」（不用填 API Key），或在 Claude Code / Cursor 中接入同一个地址，即可用自然语言读取小红书 22 个接口：笔记搜索（$0"
canonical: "https://feedmcp.com/zh/answers/can-claude-read-xiaohongshu/"
---
[问题解答](../answers.md)


# 怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？

在 **Claude 网页版/桌面版（免费版即可）** 添加远程连接器 `https://api.feedmcp.com/mcp` 并通过 **OAuth 2.1 登录点「允许」（不用填 API Key）**，或在 Claude Code / Cursor 中接入同一个地址，即可用自然语言读取小红书 22 个接口：笔记搜索（**$0.04/次**）、详情与楼中楼评论（**$0.03/次**）以及蒲公英达人数据（**$0.04/次**），失败不收费。

Claude 网页/桌面版零代码 OAuth 步骤见 [Claude 接入](https://feedmcp.com/zh/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) 与 [OAuth 双平台指南](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)；Claude Code 命令行也支持一行安装：`claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`。装好后先用免费工具 `find` 和 `describe` 查价格，再用 `call` 配合 `max_price` 取数。详见 [Claude Code 接入](https://feedmcp.com/zh/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) 和 [Cursor 接入](https://feedmcp.com/zh/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [小红书笔记详情](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.get` | $0.03（自动选择备用线路时 $0.07 / $0.10） | 一篇笔记的标题、正文、话题、封面、作者，以及点赞、收藏、评论、分享数 |
| [小红书笔记评论](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.comments.list` | $0.03（自动选择备用线路时 $0.07 / $0.10） | 一篇笔记下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [小红书评论的回复](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.comments.replies.list` | $0.03 | 一条小红书评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 |
| [蒲公英博主搜索](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.pgy.creators.search` | $0.06 | 在蒲公英按笔记内容或昵称找博主：粉丝数、图文和视频报价、阅读和互动中位数、阅读成本、视频完播率、粉丝增长，每页 20 个 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 读一下这篇小红书笔记和前两页评论，整理出用户最常问的 5 个问题

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/xiaohongshu/notes/get?id=67890abcdef1234567890abc" \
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

### 怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？

在 **Claude 网页版/桌面版（免费版即可）** 添加远程连接器 `https://api.feedmcp.com/mcp` 并通过 **OAuth 2.1 登录点「允许」（不用填 API Key）**，或在 Claude Code / Cursor 中接入同一个地址，即可用自然语言读取小红书 22 个接口：笔记搜索（**$0.04/次**）、详情与楼中楼评论（**$0.03/次**）以及蒲公英达人数据（**$0.04/次**），失败不收费。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.03 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法](https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 ChatGPT、Claude 等 AI 读取抖音视频、评论、热榜和星图达人数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
