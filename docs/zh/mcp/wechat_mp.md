---
title: "微信公众号 MCP 服务：8 个接口，让 Claude、Cursor 读微信公众号 | FeedMCP"
description: "微信公众号远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 8 个微信公众号接口，每次 $0.03 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/wechat_mp/"
---
[MCP](../mcp.md) / [微信公众号](../apis/wechat_mp.md)


# 微信公众号 MCP 服务：让 Claude、Cursor 与 AI 直接读微信公众号数据

一行配置把 **微信公众号 MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **8 个微信公众号公开数据接口**。每次 **$0.03 起**，按次付费，失败不收费，无需微信公众号账号或 Cookie。

## 1. 一行命令装进你的 AI

### Claude Code

```bash
claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp \
  --header "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Cursor (`~/.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "feedmcp": {
      "url": "https://api.feedmcp.com/mcp",
      "headers": {
        "Authorization": "Bearer fmk_live_你的Key"
      }
    }
  }
}
```

还没有 API Key？到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)用邮箱注册即送 **$0.10 免费试用额度**（不用绑卡），建议为 AI 单独建一把设好花费上限的 Key。更多客户端（WorkBuddy、DeepSeek、豆包工作、ChatGPT、Dify、n8n、OpenClaw）见 [15 个 AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

## 2. 在 AI 里可以覆盖的 8 个微信公众号接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [公众号文章全文](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `wechat_mp.articles.get` | 一篇公众号文章的标题、公众号、作者、发布时间、封面、摘要和正文 | $0.03（自动选择备用线路时 $0.05 / $0.06 / $0.08） |
| [公众号文章阅读数和互动](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `wechat_mp.articles.stats` | 一篇公众号文章的阅读数、点赞数、在看数、分享数、收藏数和评论数 | $0.03（自动选择备用线路时 $0.05） |
| [公众号文章留言](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `wechat_mp.articles.comments.list` | 一篇公众号文章下的精选留言：内容、时间、留言者和点赞数 | $0.03 |
| [公众号资料](https://feedmcp.com/zh/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `wechat_mp.accounts.get` | 公众号的名称、简介、头像和认证主体 | $0.03 |
| [公众号历史文章](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `wechat_mp.accounts.articles.list` | 一个公众号发过的文章：标题、链接、封面、摘要、发布时间，从新到旧，可翻页 | $0.03（自动选择备用线路时 $0.06） |
| [公众号留言的回复](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `wechat_mp.articles.comments.replies.list` | 公众号文章里一条留言下面的回复（包括作者回复）：内容、时间和回复者 | $0.03 |
| [公众号文章搜索](https://feedmcp.com/zh/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `wechat_mp.articles.search` | 通过微信搜一搜按关键词搜公众号文章：标题、摘要、公众号、发布时间、封面和链接，可按最新、最热排序和限定发布时间，可往后翻页 | $0.03（自动选择备用线路时 $0.05 / $0.11） |
| [公众号主体信息](https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `wechat_mp.accounts.owner.get` | 一个公众号的注册主体：公司名、主体类型、注册国家、认证状态和日期、注册时间，以及授权的第三方服务 | $0.22 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些微信公众号接口和对应价格」（免费，不扣费）
- 「调用 `wechat_mp.articles.get` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.03」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装微信公众号 MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.03 起，失败不收费。

### 使用微信公众号 MCP 需要我自己的微信公众号账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### 微信公众号 MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[微信公众号 完整 HTTP API 文档](https://feedmcp.com/zh/apis/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
