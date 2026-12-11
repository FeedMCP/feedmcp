---
title: "怎么让 Claude 或 Cursor 读取 TikTok 视频、字幕、评论、广告和 TikTok Shop？ | FeedMCP"
description: "安装 FeedMCP 的 MCP 服务 后，Claude 和 Cursor 可以直接调用 15 个 TikTok 接口（失败免费）：视频搜索、详情、评论与楼中楼回复、账号作品与热搜 $0.002/次，TikTok 广告库与 TikTok Shop 商品/评价 $0.004/次，视频字幕 $0.006/次。"
canonical: "https://feedmcp.com/zh/answers/can-claude-read-tiktok/"
---
[问题解答](../answers.md)


# 怎么让 Claude 或 Cursor 读取 TikTok 视频、字幕、评论、广告和 TikTok Shop？

安装 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) 后，Claude 和 Cursor 可以直接调用 **15 个 TikTok 接口**（失败免费）：视频搜索、详情、评论与楼中楼回复、账号作品与热搜 **$0.002/次**，TikTok 广告库与 TikTok Shop 商品/评价 **$0.004/次**，视频字幕 **$0.006/次**。

一次 `$0.10` 的免费试用额度就够你调用 50 次基础 TikTok 接口。所有字段和 YouTube、Instagram、抖音保持统一，非常适合跨境电商选品和出海社媒团队。详见 [TikTok API 页面](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [TikTok 视频搜索](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.search` | $0.002 | 按关键词搜视频，可按相关度或最多点赞排序，可限定发布时间和地区 |
| [TikTok 视频字幕](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.transcript.get` | $0.006 | TikTok 视频说了什么：全文和带时间的分段；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） |
| [TikTok 视频评论](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.comments.list` | $0.002 | 一条视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [TikTok 广告搜索](https://feedmcp.com/zh/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.ads.search` | $0.004 | 按关键词或广告主名字搜 TikTok 公开广告库（在欧洲投放的广告）：广告主、文案、视频、首次和最近投放日期、触达人数区间，每页 12 条 |
| [TikTok Shop 商品搜索](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.shop.products.search` | $0.004 | 按关键词搜 TikTok Shop 的商品：标题、价格、评分、评价数、销量、店铺和主图，可选国家，可往后翻页 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 搜一下 TikTok 上最近火的露营灯视频，提取播放最高那条的字幕和前两页评论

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

### 怎么让 Claude 或 Cursor 读取 TikTok 视频、字幕、评论、广告和 TikTok Shop？

安装 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) 后，Claude 和 Cursor 可以直接调用 **15 个 TikTok 接口**（失败免费）：视频搜索、详情、评论与楼中楼回复、账号作品与热搜 **$0.002/次**，TikTok 广告库与 TikTok Shop 商品/评价 **$0.004/次**，视频字幕 **$0.006/次**。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.002 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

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

网页版: https://feedmcp.com/zh/answers/can-claude-read-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
