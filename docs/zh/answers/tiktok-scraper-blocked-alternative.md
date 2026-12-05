---
title: "TikTok 爬虫总被验证码拦截或返回空数据，有什么按次付费 API 替代？ | FeedMCP"
description: "自建 TikTok 爬虫极易被 X-Bogus / msToken 和滑块验证码拦死。FeedMCP 提供 15 个开箱即用的 TikTok 接口：视频、评论、账号与热搜 $0.002/次，广告库和 TikTok Shop $0.004/次，视频字幕 $0.006/次，失败或拿不到数据时自动免费不扣钱。"
canonical: "https://feedmcp.com/zh/answers/tiktok-scraper-blocked-alternative/"
---
[问题解答](../answers.md)


# TikTok 爬虫总被验证码拦截或返回空数据，有什么按次付费 API 替代？

自建 TikTok 爬虫极易被 `X-Bogus` / `msToken` 和滑块验证码拦死。**FeedMCP 提供 15 个开箱即用的 TikTok 接口**：视频、评论、账号与热搜 **$0.002/次**，广告库和 TikTok Shop **$0.004/次**，视频字幕 **$0.006/次**，失败或拿不到数据时**自动免费不扣钱**。

不需要买昂贵的住宅代理或按月订阅，注册即送 $0.10（可调 50 次基础接口）先验证数据质量。对比方案见 [抖音与 TikTok 数据 API 对比](https://feedmcp.com/zh/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [TikTok 视频搜索](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.search` | $0.002 | 按关键词搜视频，可按相关度或最多点赞排序，可限定发布时间和地区 |
| [TikTok 视频详情](https://feedmcp.com/zh/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.get` | $0.002 | 一条视频的文案、话题、封面、时长、作者，以及播放、点赞、评论、分享、收藏数 |
| [TikTok 视频评论](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.comments.list` | $0.002 | 一条视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [TikTok 视频字幕](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.transcript.get` | $0.006 | TikTok 视频说了什么：全文和带时间的分段；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 在 TikTok 搜一下「standing desk」最热门的 5 条视频并列出播放和点赞数

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/tiktok/videos/search" \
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

### TikTok 爬虫总被验证码拦截或返回空数据，有什么按次付费 API 替代？

自建 TikTok 爬虫极易被 `X-Bogus` / `msToken` 和滑块验证码拦死。**FeedMCP 提供 15 个开箱即用的 TikTok 接口**：视频、评论、账号与热搜 **$0.002/次**，广告库和 TikTok Shop **$0.004/次**，视频字幕 **$0.006/次**，失败或拿不到数据时**自动免费不扣钱**。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.002 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [TikHub 有远程 MCP 服务吗？怎么让 Claude 或 Cursor 用统一格式调用抖音、小红书和 X 接口？](https://feedmcp.com/zh/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取 TikTok 视频、字幕、评论、广告和 TikTok Shop？](https://feedmcp.com/zh/answers/can-claude-read-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么批量导出 TikTok 视频评论成 CSV，用来找跨境选品痛点？](https://feedmcp.com/zh/answers/export-tiktok-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/tiktok-scraper-blocked-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
