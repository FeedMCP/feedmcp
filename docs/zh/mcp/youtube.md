---
title: "YouTube MCP 服务：8 个接口，让 Claude、Cursor 读 YouTube | FeedMCP"
description: "YouTube 远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 8 个 YouTube 接口，每次 $0.002 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/youtube/"
---
[MCP](../mcp.md) / [YouTube](../apis/youtube.md)


# YouTube MCP 服务：让 Claude、Cursor 与 AI 直接读 YouTube 数据

一行配置把 **YouTube MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **8 个 YouTube 公开数据接口**。每次 **$0.002 起**，按次付费，失败不收费，无需 YouTube 账号或 Cookie。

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

## 2. 在 AI 里可以覆盖的 8 个 YouTube 接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [YouTube 视频搜索](https://feedmcp.com/zh/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `youtube.videos.search` | 按关键词搜视频，可限定上传时间、语言和国家 | $0.002 |
| [YouTube 视频详情](https://feedmcp.com/zh/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `youtube.videos.get` | 一个视频的标题、简介、关键词、时长、频道，以及播放、点赞、评论数和发布时间 | $0.002 |
| [YouTube 视频评论](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `youtube.videos.comments.list` | 一个视频下的评论：内容、时间、评论者、点赞数和回复数，可按热门或最新排序 | $0.002 |
| [YouTube 频道资料](https://feedmcp.com/zh/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `youtube.channels.get` | 频道的名字、简介、头像、国家、认证，以及订阅数、视频数和总播放量 | $0.002 |
| [YouTube 频道的视频](https://feedmcp.com/zh/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `youtube.channels.videos.list` | 一个频道发过的视频，从新到旧，带播放量，可翻页 | $0.002 |
| [YouTube 评论的回复](https://feedmcp.com/zh/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `youtube.videos.comments.replies.list` | 一条 YouTube 评论下面的回复：内容、时间、回复者和点赞数，可往后翻页 | $0.002 |
| [YouTube 频道搜索](https://feedmcp.com/zh/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `youtube.channels.search` | 按关键词找 YouTube 频道：UC 开头的频道 ID、名字、@用户名、简介、头像和订阅数，每页 20 个 | $0.002 |
| [YouTube 视频字幕](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `youtube.videos.transcript.get` | YouTube 视频的字幕全文和带时间的分段，可选语言；用平台自带字幕，不限视频长度 | $0.006 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些 YouTube 接口和对应价格」（免费，不扣费）
- 「调用 `youtube.videos.search` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.002」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装 YouTube MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.002 起，失败不收费。

### 使用 YouTube MCP 需要我自己的 YouTube 账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### YouTube MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[YouTube 完整 HTTP API 文档](https://feedmcp.com/zh/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
