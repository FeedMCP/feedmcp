---
title: "视频号 MCP 服务：7 个接口，让 Claude、Cursor 读视频号 | FeedMCP"
description: "视频号远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 7 个视频号接口，每次 $0.025 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/wechat_channels/"
---
[MCP](../mcp.md) / [视频号](../apis/wechat_channels.md)


# 视频号 MCP 服务：让 Claude、Cursor 与 AI 直接读视频号数据

一行配置把 **视频号 MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **7 个视频号公开数据接口**。每次 **$0.025 起**，按次付费，失败不收费，无需视频号账号或 Cookie。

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

## 2. 在 AI 里可以覆盖的 7 个视频号接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [视频号账号资料](https://feedmcp.com/zh/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `wechat_channels.users.get` | 视频号的名字、简介、头像、地区、认证和作品数 | $0.03 |
| [视频号账号的作品](https://feedmcp.com/zh/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `wechat_channels.users.videos.list` | 一个视频号发过的作品，从新到旧，带点赞、收藏、转发和评论数，可翻页 | $0.03 |
| [视频号作品详情](https://feedmcp.com/zh/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `wechat_channels.videos.get` | 一条作品的文案、封面、时长、作者，以及点赞、收藏、转发和评论数 | $0.03 |
| [视频号作品评论](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `wechat_channels.videos.comments.list` | 一条作品下的评论：内容、时间、评论者、地区和点赞数，可翻页 | $0.03 |
| [视频号视频搜索](https://feedmcp.com/zh/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `wechat_channels.videos.search` | 通过微信搜一搜按关键词搜视频号视频：文案、作者、发布时间、时长、封面，可按最新、最热、发布时间和时长筛选，可往后翻页 | $0.03（自动选择备用线路时 $0.11） |
| [视频号评论的回复](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `wechat_channels.videos.comments.replies.list` | 一条视频号评论下面的回复：内容、时间、回复者和点赞数，可往后翻页 | $0.025 |
| [视频号直播回放](https://feedmcp.com/zh/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `wechat_channels.users.live_replays.list` | 一个视频号的直播回放：标题、开播时间、时长、封面，以及点赞、评论、转发和收藏数，可往后翻页 | $0.09 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些视频号接口和对应价格」（免费，不扣费）
- 「调用 `wechat_channels.users.get` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.03」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装视频号 MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.025 起，失败不收费。

### 使用视频号 MCP 需要我自己的视频号账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### 视频号 MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[视频号 完整 HTTP API 文档](https://feedmcp.com/zh/apis/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
