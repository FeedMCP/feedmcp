---
title: "不需要 Instagram 账号登录，怎么让 AI 读取 Instagram 帖子、Reels 和评论？ | FeedMCP"
description: "使用 FeedMCP 可以在不登录 Instagram 账号、不申请 Meta Graph 商业授权的情况下，通过 9 个接口 读取公开主页资料（$0.002）、账号帖子/Reels 搜索/话题帖子/评论与回复（$0.003/次）、账号搜索（$0.004/次）以及视频字幕（$0.006/次），失败不收费。"
canonical: "https://feedmcp.com/zh/answers/can-ai-read-instagram/"
---
[问题解答](../answers.md)


# 不需要 Instagram 账号登录，怎么让 AI 读取 Instagram 帖子、Reels 和评论？

使用 FeedMCP 可以在**不登录 Instagram 账号、不申请 Meta Graph 商业授权**的情况下，通过 **9 个接口** 读取公开主页资料（**$0.002**）、账号帖子/Reels 搜索/话题帖子/评论与回复（**$0.003/次**）、账号搜索（**$0.004/次**）以及视频字幕（**$0.006/次**），失败不收费。

非常适合海外 DTC 品牌监测竞品 Reels 表现、挖掘海外用户评论反馈和做网红筛选。详见 [Instagram API 页面](https://feedmcp.com/zh/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [Instagram 账号资料](https://feedmcp.com/zh/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `instagram.users.get` | $0.002 | 账号的名字、用户名、简介、头像、外链、认证，以及粉丝和关注数 |
| [Instagram 账号的帖子](https://feedmcp.com/zh/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `instagram.users.posts.list` | $0.003 | 一个账号发过的帖子和 Reels，从新到旧，可翻页 |
| [Instagram Reels 搜索](https://feedmcp.com/zh/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `instagram.reels.search` | $0.003 | 按关键词搜 Reels 短视频，带播放、点赞、评论和分享数 |
| [Instagram 帖子评论](https://feedmcp.com/zh/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `instagram.posts.comments.list` | $0.003 | 一个帖子下的评论：内容、时间、评论者、点赞数和回复数，可按最新或热门排序 |
| [Instagram 视频字幕](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `instagram.posts.transcript.get` | $0.006 | Instagram Reel 或视频帖说了什么：全文和带时间的分段；AI 转写，只做 2 分钟以内的视频 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 查一下这个 Instagram 账号最近 10 条帖子的互动率，并把互动最高那条 Reels 的字幕和评论总结给我

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/instagram/users/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.002"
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

### 不需要 Instagram 账号登录，怎么让 AI 读取 Instagram 帖子、Reels 和评论？

使用 FeedMCP 可以在**不登录 Instagram 账号、不申请 Meta Graph 商业授权**的情况下，通过 **9 个接口** 读取公开主页资料（**$0.002**）、账号帖子/Reels 搜索/话题帖子/评论与回复（**$0.003/次**）、账号搜索（**$0.004/次**）以及视频字幕（**$0.006/次**），失败不收费。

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

网页版: https://feedmcp.com/zh/answers/can-ai-read-instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
