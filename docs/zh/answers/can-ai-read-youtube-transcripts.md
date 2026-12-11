---
title: "怎么让 AI 批量获取 YouTube 视频字幕、评论和频道视频列表？ | FeedMCP"
description: "FeedMCP 提供 8 个 YouTube 接口（失败或无字幕均不扣费）：视频搜索、视频详情、评论及回复、频道搜索与频道视频列表 $0.002/次，带时间戳的字幕全文（youtube.videos.transcript.get）$0.006/次，可通过 MCP 或 HTTP 直接调用。"
canonical: "https://feedmcp.com/zh/answers/can-ai-read-youtube-transcripts/"
---
[问题解答](../answers.md)


# 怎么让 AI 批量获取 YouTube 视频字幕、评论和频道视频列表？

FeedMCP 提供 **8 个 YouTube 接口**（失败或无字幕均不扣费）：视频搜索、视频详情、评论及回复、频道搜索与频道视频列表 **$0.002/次**，**带时间戳的字幕全文（`youtube.videos.transcript.get`）$0.006/次**，可通过 MCP 或 HTTP 直接调用。

无需申请 Google Cloud YouTube Data API 配额，也不会在云服务器 IP 上遇到字幕抓取被封的问题。获取字幕返回全文和带时间戳的分段，方便 AI 直接总结长视频并定位关键片段。详见 [YouTube API](https://feedmcp.com/zh/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [YouTube 视频字幕](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `youtube.videos.transcript.get` | $0.006 | YouTube 视频的字幕全文和带时间的分段，可选语言；用平台自带字幕，不限视频长度 |
| [YouTube 视频搜索](https://feedmcp.com/zh/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `youtube.videos.search` | $0.002 | 按关键词搜视频，可限定上传时间、语言和国家 |
| [YouTube 视频评论](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `youtube.videos.comments.list` | $0.002 | 一个视频下的评论：内容、时间、评论者、点赞数和回复数，可按热门或最新排序 |
| [YouTube 频道的视频](https://feedmcp.com/zh/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `youtube.channels.videos.list` | $0.002 | 一个频道发过的视频，从新到旧，带播放量，可翻页 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 获取这条 YouTube 视频的完整字幕和点赞最高的 20 条评论，帮我总结核心观点和观众争议点

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/youtube/videos/transcript/get?id=dQw4w9WgXcQ" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.006"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.002 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 怎么让 AI 批量获取 YouTube 视频字幕、评论和频道视频列表？

FeedMCP 提供 **8 个 YouTube 接口**（失败或无字幕均不扣费）：视频搜索、视频详情、评论及回复、频道搜索与频道视频列表 **$0.002/次**，**带时间戳的字幕全文（`youtube.videos.transcript.get`）$0.006/次**，可通过 MCP 或 HTTP 直接调用。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.002 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法](https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 ChatGPT、Claude 等 AI 读取抖音视频、评论、热榜和星图达人数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/can-ai-read-youtube-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
