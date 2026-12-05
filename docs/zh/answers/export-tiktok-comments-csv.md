---
title: "怎么批量导出 TikTok 视频评论成 CSV，用来找跨境选品痛点？ | FeedMCP"
description: "使用 FeedMCP 的 tiktok.videos.comments.list（$0.002/页，每页 20 条，抓 100 条评论仅 $0.01）按 cursor 翻页即可轻松导出 CSV，并可用 tiktok.videos.comments.replies.list（$0.002/页）抓取楼中楼追问，失"
canonical: "https://feedmcp.com/zh/answers/export-tiktok-comments-csv/"
---
[问题解答](../answers.md)


# 怎么批量导出 TikTok 视频评论成 CSV，用来找跨境选品痛点？

使用 FeedMCP 的 `tiktok.videos.comments.list`（**$0.002/页**，每页 20 条，抓 100 条评论仅 **$0.01**）按 `cursor` 翻页即可轻松导出 CSV，并可用 `tiktok.videos.comments.replies.list`（**$0.002/页**）抓取楼中楼追问，失败不收费。

跨境卖家常用来挖掘爆款视频下面买家问得最多的「在哪买」「有没有更大号」「能不能运到 XX 国家」等购买意图评论。你还可以把 `tiktok.shop.products.reviews.list` 的商品评价一起导出来交叉验证。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [TikTok 视频评论](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.comments.list` | $0.002 | 一条视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [TikTok 评论的回复](https://feedmcp.com/zh/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.comments.replies.list` | $0.002 | 一条 TikTok 评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 |
| [TikTok Shop 商品评价](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.shop.products.reviews.list` | $0.004 | 一个商品的买家评价：内容、星级、时间、买的规格、图片，以及是否已验证购买，每页约 10 条，可往后翻页 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 抓取这条 TikTok 爆款视频的前 5 页评论，筛出所有询问购买链接、价格或吐槽缺点的评论

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/tiktok/videos/comments/list?id=7700200904678559006" \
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

### 怎么批量导出 TikTok 视频评论成 CSV，用来找跨境选品痛点？

使用 FeedMCP 的 `tiktok.videos.comments.list`（**$0.002/页**，每页 20 条，抓 100 条评论仅 **$0.01**）按 `cursor` 翻页即可轻松导出 CSV，并可用 `tiktok.videos.comments.replies.list`（**$0.002/页**）抓取楼中楼追问，失败不收费。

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
- [怎么批量导出小红书笔记评论（含楼中楼回复）成 CSV / Excel？](https://feedmcp.com/zh/answers/export-xiaohongshu-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/export-tiktok-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
