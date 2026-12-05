---
title: "云服务器跑 youtube-transcript-api 被封 IP 了怎么办？ | FeedMCP"
description: "YouTube 对 AWS、GCP、Vercel、Cloudflare 等机房 IP 的字幕抓取拦截极严。直接改调 FeedMCP 的 youtube.videos.transcript.get（$0.006/次，无字幕或失败不扣费）即可彻底摆脱 IP 被封问题，还顺带支持 TikTok、Instagram、"
canonical: "https://feedmcp.com/zh/answers/youtube-transcript-api-ip-blocked/"
---
[问题解答](../answers.md)


# 云服务器跑 youtube-transcript-api 被封 IP 了怎么办？

YouTube 对 AWS、GCP、Vercel、Cloudflare 等机房 IP 的字幕抓取拦截极严。直接改调 **FeedMCP 的 `youtube.videos.transcript.get`**（**$0.006/次**，无字幕或失败不扣费）即可彻底摆脱 IP 被封问题，还顺带支持 **TikTok、Instagram、X、LinkedIn、Reddit 和 Meta 广告** 的统一字幕接口。

返回包含完整纯文本 `text` 和带 `start`/`duration` 的时间分段 `segments`，直接喂给 LLM 总结或做向量索引最省事。详见 [多平台字幕提取指南](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [YouTube 视频字幕](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `youtube.videos.transcript.get` | $0.006 | YouTube 视频的字幕全文和带时间的分段，可选语言；用平台自带字幕，不限视频长度 |
| [TikTok 视频字幕](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.transcript.get` | $0.006 | TikTok 视频说了什么：全文和带时间的分段；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） |
| [Instagram 视频字幕](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `instagram.posts.transcript.get` | $0.006 | Instagram Reel 或视频帖说了什么：全文和带时间的分段；AI 转写，只做 2 分钟以内的视频 |
| [X 视频字幕](https://feedmcp.com/zh/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.posts.transcript.get` | $0.006 | X 帖子里的视频说了什么，全文；AI 转写，只做 2 分钟以内的视频 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 帮我提取这条 YouTube 视频的字幕，并按时间节点列出 5 个核心结论

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/youtube/videos/transcript/get" \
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

### 云服务器跑 youtube-transcript-api 被封 IP 了怎么办？

YouTube 对 AWS、GCP、Vercel、Cloudflare 等机房 IP 的字幕抓取拦截极严。直接改调 **FeedMCP 的 `youtube.videos.transcript.get`**（**$0.006/次**，无字幕或失败不扣费）即可彻底摆脱 IP 被封问题，还顺带支持 **TikTok、Instagram、X、LinkedIn、Reddit 和 Meta 广告** 的统一字幕接口。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.006 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [TikHub 有远程 MCP 服务吗？怎么让 Claude 或 Cursor 用统一格式调用抖音、小红书和 X 接口？](https://feedmcp.com/zh/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取 TikTok 视频、字幕、评论、广告和 TikTok Shop？](https://feedmcp.com/zh/answers/can-claude-read-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 AI 批量获取 YouTube 视频字幕、评论和频道视频列表？](https://feedmcp.com/zh/answers/can-ai-read-youtube-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
