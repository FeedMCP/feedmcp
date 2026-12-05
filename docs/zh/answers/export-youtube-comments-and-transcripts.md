---
title: "怎么批量导出 YouTube 频道视频的字幕和评论区？ | FeedMCP"
description: "先用 youtube.channels.videos.list（$0.002/页）拿到目标频道的视频 ID 列表，再对每个视频循环调用 youtube.videos.transcript.get（$0.006）和 youtube.videos.comments.list（$0.002/页）。处理 20 个视频"
canonical: "https://feedmcp.com/zh/answers/export-youtube-comments-and-transcripts/"
---
[问题解答](../answers.md)


# 怎么批量导出 YouTube 频道视频的字幕和评论区？

先用 `youtube.channels.videos.list`（**$0.002/页**）拿到目标频道的视频 ID 列表，再对每个视频循环调用 `youtube.videos.transcript.get`（**$0.006**）和 `youtube.videos.comments.list`（**$0.002/页**）。处理 20 个视频的字幕和首页评论总共只需 **$0.162**。

字幕接口会同时返回平台原始字幕（或 2 分钟以内短视频的 AI 转写），没有字幕的视频会返回 `not_found` 且不扣费。详见 [多平台视频字幕提取指南](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [YouTube 频道的视频](https://feedmcp.com/zh/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `youtube.channels.videos.list` | $0.002 | 一个频道发过的视频，从新到旧，带播放量，可翻页 |
| [YouTube 视频字幕](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `youtube.videos.transcript.get` | $0.006 | YouTube 视频的字幕全文和带时间的分段，可选语言；用平台自带字幕，不限视频长度 |
| [YouTube 视频评论](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `youtube.videos.comments.list` | $0.002 | 一个视频下的评论：内容、时间、评论者、点赞数和回复数，可按热门或最新排序 |
| [YouTube 评论的回复](https://feedmcp.com/zh/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `youtube.videos.comments.replies.list` | $0.002 | 一条 YouTube 评论下面的回复：内容、时间、回复者和点赞数，可往后翻页 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 列出这个 YouTube 频道最近 5 个视频，并抓最新两个视频的字幕总结核心内容

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/youtube/channels/videos/list" \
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

### 怎么批量导出 YouTube 频道视频的字幕和评论区？

先用 `youtube.channels.videos.list`（**$0.002/页**）拿到目标频道的视频 ID 列表，再对每个视频循环调用 `youtube.videos.transcript.get`（**$0.006**）和 `youtube.videos.comments.list`（**$0.002/页**）。处理 20 个视频的字幕和首页评论总共只需 **$0.162**。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.002 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 AI 批量获取 YouTube 视频字幕、评论和频道视频列表？](https://feedmcp.com/zh/answers/can-ai-read-youtube-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么批量导出小红书笔记评论（含楼中楼回复）成 CSV / Excel？](https://feedmcp.com/zh/answers/export-xiaohongshu-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么批量导出某个微信公众号的历史文章列表和正文？](https://feedmcp.com/zh/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [有能查微信公众号文章阅读数、点赞、在看和转发数的 API 吗？](https://feedmcp.com/zh/answers/get-wechat-article-reads-likes-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么低成本导出抖音视频评论区数据做用户反馈分析？](https://feedmcp.com/zh/answers/export-douyin-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/export-youtube-comments-and-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
