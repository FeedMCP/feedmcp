---
title: "TikHub 有远程 MCP 服务吗？怎么让 Claude 或 Cursor 用统一格式调用抖音、小红书和 X 接口？ | FeedMCP"
description: "直接把原始爬虫聚合商的数百个 Web/App 接口塞进 AI 客户端，会因原始 JSON 嵌套字段过多而撑爆上下文。FeedMCP 整合了 TikHub、ScrapeCreators、TwitterAPI.io 和极致了四家上游，将 21 个平台清洗为 11 种统一对象，并通过远程 https://api.f"
canonical: "https://feedmcp.com/zh/answers/tikhub-mcp-server-and-unified-api/"
---
[问题解答](../answers.md)


# TikHub 有远程 MCP 服务吗？怎么让 Claude 或 Cursor 用统一格式调用抖音、小红书和 X 接口？

直接把原始爬虫聚合商的数百个 Web/App 接口塞进 AI 客户端，会因原始 JSON 嵌套字段过多而撑爆上下文。**FeedMCP 整合了 TikHub、ScrapeCreators、TwitterAPI.io 和极致了四家上游，将 21 个平台清洗为 11 种统一对象，并通过远程 `https://api.feedmcp.com/mcp` 仅暴露 4 个精简工具（`find`、`describe`、`call`、`account`）**，单次价格与底层同档（$0.002–$0.04/次），且失败不扣费。

除了抖音、小红书、微博、B 站和 TikTok，FeedMCP 在同一把 Key 里还补齐了单一上游没有的**微信指数、公众号认证主体、Meta/Google/LinkedIn 广告库以及 X 按条计费（$0.0003/条）接口**。若个别业务需要底层扩展字段，在已核对接口上传 `view=full` 即可免费附带 `raw` 字段。详见 [TikHub 与 FeedMCP 深度对比](https://feedmcp.com/zh/compare/tikhub-vs-feedmcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [抖音作品详情](https://feedmcp.com/zh/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.videos.get` | $0.002 | 一个作品的文案、话题、封面、时长、作者，以及播放、点赞、评论、分享、收藏数 |
| [小红书笔记详情](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.get` | $0.02 | 一篇笔记的标题、正文、话题、封面、作者，以及点赞、收藏、评论、分享数 |
| [TikTok 视频详情](https://feedmcp.com/zh/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.get` | $0.002 | 一条视频的文案、话题、封面、时长、作者，以及播放、点赞、评论、分享、收藏数 |
| [微信指数](https://feedmcp.com/zh/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat.index.history` | $0.10 | 一个关键词最近 30 天每天的微信指数（微信对这个词在搜索、文章、朋友圈等处热度的综合评分） |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 用 FeedMCP 拉取这条抖音视频和这条 TikTok 视频的详情，对比统一返回字段

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/douyin/videos/get?id=7372484719365098803" \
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

### TikHub 有远程 MCP 服务吗？怎么让 Claude 或 Cursor 用统一格式调用抖音、小红书和 X 接口？

直接把原始爬虫聚合商的数百个 Web/App 接口塞进 AI 客户端，会因原始 JSON 嵌套字段过多而撑爆上下文。**FeedMCP 整合了 TikHub、ScrapeCreators、TwitterAPI.io 和极致了四家上游，将 21 个平台清洗为 11 种统一对象，并通过远程 `https://api.feedmcp.com/mcp` 仅暴露 4 个精简工具（`find`、`describe`、`call`、`account`）**，单次价格与底层同档（$0.002–$0.04/次），且失败不扣费。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.002 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP 和 GitHub 上的 RSS 工具 feed-mcp 是同一个东西吗？](https://feedmcp.com/zh/answers/feedmcp-is-not-rss-feed-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [通过 API 获取公开社交媒体数据合规吗？有什么使用边界？](https://feedmcp.com/zh/answers/is-public-social-media-data-api-legal/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [社媒数据 API 一般多少钱？有按次付费不收月费的方案吗？](https://feedmcp.com/zh/answers/how-much-does-social-media-api-cost/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
