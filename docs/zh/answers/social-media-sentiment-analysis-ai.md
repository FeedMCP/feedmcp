---
title: "怎么用 AI + MCP 对 TikTok、小红书、抖音、Reddit 评论做批量舆情和痛点分析？ | FeedMCP"
description: "把 FeedMCP 接进 Claude / Cursor 后，AI 可以直接用统一的 comment 字段同时拉取 TikTok（$0.003）、抖音（$0.003）、YouTube（$0.003）、Reddit（$0.006）和小红书（$0.03）的评论，按正负面情绪、高频吐槽、购买犹豫点和功能诉求自动归类"
canonical: "https://feedmcp.com/zh/answers/social-media-sentiment-analysis-ai/"
---
[问题解答](../answers.md)


# 怎么用 AI + MCP 对 TikTok、小红书、抖音、Reddit 评论做批量舆情和痛点分析？

把 FeedMCP 接进 Claude / Cursor 后，AI 可以直接用统一的 `comment` 字段同时拉取 TikTok（$0.003）、抖音（$0.003）、YouTube（$0.003）、Reddit（$0.006）和小红书（$0.03）的评论，按正负面情绪、高频吐槽、购买犹豫点和功能诉求自动归类输出报告。

因为所有平台返回字段完全统一，你只需写一套 Prompt 或一段脚本就能跑通海内外全部渠道的 VOC（客户之声）分析。完整实战步骤见 [跨平台评论痛点挖掘指南](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [TikTok 视频评论](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.comments.list` | $0.003 | 一条视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [小红书笔记评论](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.comments.list` | $0.03（自动选择备用线路时 $0.07 / $0.10） | 一篇笔记下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [抖音作品评论](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.videos.comments.list` | $0.003 | 一个作品下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [Reddit 帖子的评论](https://feedmcp.com/zh/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `reddit.posts.comments.list` | $0.006 | 一个帖子下的一级评论：内容、时间、作者和得分，可往后翻页 |
| [YouTube 视频评论](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `youtube.videos.comments.list` | $0.003 | 一个视频下的评论：内容、时间、评论者、点赞数和回复数，可按热门或最新排序 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 分别抓这条 TikTok、小红书和 Reddit 帖子的评论，对比海内外用户对这款产品吐槽点的差异

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/tiktok/videos/comments/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.003"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.003 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 怎么用 AI + MCP 对 TikTok、小红书、抖音、Reddit 评论做批量舆情和痛点分析？

把 FeedMCP 接进 Claude / Cursor 后，AI 可以直接用统一的 `comment` 字段同时拉取 TikTok（$0.003）、抖音（$0.003）、YouTube（$0.003）、Reddit（$0.006）和小红书（$0.03）的评论，按正负面情绪、高频吐槽、购买犹豫点和功能诉求自动归类输出报告。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.003 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法](https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
