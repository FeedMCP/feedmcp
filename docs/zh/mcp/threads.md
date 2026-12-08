---
title: "Threads MCP 服务：5 个接口，让 Claude、Cursor 读 Threads | FeedMCP"
description: "Threads 远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 5 个 Threads 接口，每次 $0.003 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/threads/"
---
[MCP](../mcp.md) / [Threads](../apis/threads.md)


# Threads MCP 服务：让 Claude、Cursor 与 AI 直接读 Threads 数据

一行配置把 **Threads MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **5 个 Threads 公开数据接口**。每次 **$0.003 起**，按次付费，失败不收费，无需 Threads 账号或 Cookie。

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

还没有 API Key？到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)用邮箱注册即送 **$0.10 免费试用额度**（不用绑卡），建议为 AI 单独建一把设好花费上限的 Key。更多客户端（WorkBuddy、DeepSeek、豆包工作、ChatGPT、Dify、n8n、OpenClaw）见 [12 个 AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

## 2. 在 AI 里可以覆盖的 5 个 Threads 接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [Threads 帖子搜索](https://feedmcp.com/zh/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `threads.posts.search` | 按关键词搜帖子，带点赞、回复、转发和引用数 | $0.003 |
| [Threads 帖子详情](https://feedmcp.com/zh/apis/threads/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `threads.posts.get` | 一条帖子的正文、图片、作者，以及点赞、回复、转发和引用数 | $0.003 |
| [Threads 帖子的回复](https://feedmcp.com/zh/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `threads.posts.replies.list` | 一条帖子下的第一批回复：内容、时间、回复者和点赞数 | $0.003 |
| [Threads 账号资料](https://feedmcp.com/zh/apis/threads/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `threads.users.get` | 账号的名字、用户名、简介、头像、认证和粉丝数 | $0.003 |
| [Threads 账号的帖子](https://feedmcp.com/zh/apis/threads/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `threads.users.posts.list` | 一个账号最近发的帖子（一次给全，通常 15–30 条），带点赞、回复、转发和引用数 | $0.004 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些 Threads 接口和对应价格」（免费，不扣费）
- 「调用 `threads.posts.search` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.003」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装 Threads MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.003 起，失败不收费。

### 使用 Threads MCP 需要我自己的 Threads 账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### Threads MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[Threads 完整 HTTP API 文档](https://feedmcp.com/zh/apis/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
