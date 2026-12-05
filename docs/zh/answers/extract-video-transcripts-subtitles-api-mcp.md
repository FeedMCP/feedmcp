---
title: "怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？ | FeedMCP"
description: "通过 FeedMCP 的 7 个平台视频字幕提取接口（tiktok.videos.transcript.get、youtube.videos.transcript.get、instagram.posts.transcript.get、x.posts.transcript.get、reddit.posts.tr"
canonical: "https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/"
---
[问题解答](../answers.md)


# 怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？

通过 FeedMCP 的 **7 个平台视频字幕提取接口**（`tiktok.videos.transcript.get`、`youtube.videos.transcript.get`、`instagram.posts.transcript.get`、`x.posts.transcript.get`、`reddit.posts.transcript.get`、`linkedin.posts.transcript.get`、`meta.ads.transcript.get`），传入视频 ID 或链接即可直接拿到清洗好的完整纯文本逐字稿（`text`）和带毫秒时间戳的分段字幕（`segments`），每次调用 **$0.006**，无字幕或视频超过 2 分钟 AI 转写上限时**返回明确提示且不扣费**。

相比自己下载几十 MB 视频再用 Whisper 本地转写，直接调字幕接口速度快 10 倍、成本低 90%，而且非常适合让 Claude 或 Cursor 一次性拉取 10 条爆款短视频的口播稿做黄金前 3 秒钩子（Hook）拆解。完整 Python 代码示例见 [多平台视频字幕提取指南](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [TikTok 视频字幕](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.transcript.get` | $0.006 | TikTok 视频说了什么：全文和带时间的分段；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） |
| [YouTube 视频字幕](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `youtube.videos.transcript.get` | $0.006 | YouTube 视频的字幕全文和带时间的分段，可选语言；用平台自带字幕，不限视频长度 |
| [Instagram 视频字幕](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `instagram.posts.transcript.get` | $0.006 | Instagram Reel 或视频帖说了什么：全文和带时间的分段；AI 转写，只做 2 分钟以内的视频 |
| [X 视频字幕](https://feedmcp.com/zh/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.posts.transcript.get` | $0.006 | X 帖子里的视频说了什么，全文；AI 转写，只做 2 分钟以内的视频 |
| [Meta 广告视频字幕](https://feedmcp.com/zh/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `meta.ads.transcript.get` | $0.006 | Meta 广告库里一条视频广告说了什么，全文；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 用 FeedMCP 提取这 3 条 TikTok 视频和 YouTube 视频的逐字稿，对比它们开头前 5 秒的文案套路

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/youtube/videos/transcript/get?id=dQw4w9WgXcQ" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.006"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.006 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？

通过 FeedMCP 的 **7 个平台视频字幕提取接口**（`tiktok.videos.transcript.get`、`youtube.videos.transcript.get`、`instagram.posts.transcript.get`、`x.posts.transcript.get`、`reddit.posts.transcript.get`、`linkedin.posts.transcript.get`、`meta.ads.transcript.get`），传入视频 ID 或链接即可直接拿到清洗好的完整纯文本逐字稿（`text`）和带毫秒时间戳的分段字幕（`segments`），每次调用 **$0.006**，无字幕或视频超过 2 分钟 AI 转写上限时**返回明确提示且不扣费**。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.006 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [TikHub 有远程 MCP 服务吗？怎么让 Claude 或 Cursor 用统一格式调用抖音、小红书和 X 接口？](https://feedmcp.com/zh/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取 TikTok 视频、字幕、评论、广告和 TikTok Shop？](https://feedmcp.com/zh/answers/can-claude-read-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 AI 批量获取 YouTube 视频字幕、评论和频道视频列表？](https://feedmcp.com/zh/answers/can-ai-read-youtube-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不需要 Instagram 账号登录，怎么让 AI 读取 Instagram 帖子、Reels 和评论？](https://feedmcp.com/zh/answers/can-ai-read-instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
