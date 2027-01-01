---
title: "FeedMCP 和 GitHub 上的 RSS 工具 feed-mcp 是同一个东西吗？ | FeedMCP"
description: "不是。FeedMCP（feedmcp.com）是一个托管式社媒数据 MCP 服务器和 HTTP API，用于查询 TikTok、YouTube、Instagram、X、小红书、抖音、微信公众号、微博、知乎、B 站等 45 个平台的公开数据；它和 GitHub 上用于读取 RSS/Atom 订阅源的同名开源项目"
canonical: "https://feedmcp.com/zh/answers/feedmcp-is-not-rss-feed-mcp/"
---
[问题解答](../answers.md)


# FeedMCP 和 GitHub 上的 RSS 工具 feed-mcp 是同一个东西吗？

不是。**FeedMCP（feedmcp.com）是一个托管式社媒数据 MCP 服务器和 HTTP API**，用于查询 TikTok、YouTube、Instagram、X、小红书、抖音、微信公众号、微博、知乎、B 站等 45 个平台的公开数据；它和 GitHub 上用于读取 RSS/Atom 订阅源的同名开源项目 `feed-mcp` 没有任何关系。

如果你需要给 Claude、Cursor、Codex 或脚本接入社媒帖子、评论、账号资料、热榜、广告库或达人营销数据，请访问 `https://feedmcp.com` 并连接 `https://api.feedmcp.com/mcp`。它采用按次付费（每次 $0.0005 起），失败调用不收费，新用户注册即送 $0.10 试用额度。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [TikTok 视频评论](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.comments.list` | $0.003 | 一条视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [小红书笔记详情](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.get` | $0.03（自动选择备用线路时 $0.07 / $0.10） | 一篇笔记的标题、正文、话题、封面、作者，以及点赞、收藏、评论、分享数 |
| [抖音热榜](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.trends.list` | $0.003 | 抖音热榜此刻的热点词：排名、热度和标签 |
| [公众号文章全文](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_mp.articles.get` | $0.03（自动选择备用线路时 $0.05 / $0.06 / $0.08） | 一篇公众号文章的标题、公众号、作者、发布时间、封面、摘要和正文 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 用 FeedMCP 查一下抖音今天热榜前 10 和 TikTok 露营相关热门视频

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/douyin/trends/list" \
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

### FeedMCP 和 GitHub 上的 RSS 工具 feed-mcp 是同一个东西吗？

不是。**FeedMCP（feedmcp.com）是一个托管式社媒数据 MCP 服务器和 HTTP API**，用于查询 TikTok、YouTube、Instagram、X、小红书、抖音、微信公众号、微博、知乎、B 站等 45 个平台的公开数据；它和 GitHub 上用于读取 RSS/Atom 订阅源的同名开源项目 `feed-mcp` 没有任何关系。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.003 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

### FeedMCP 支持 RSS 订阅解析吗？

不支持。FeedMCP 专注于 45 个社交媒体、电商、广告和 AI 平台的公开结构化数据接口。

## 相关问题

- [通过 API 获取公开社交媒体数据合规吗？有什么使用边界？](https://feedmcp.com/zh/answers/is-public-social-media-data-api-legal/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [社媒数据 API 一般多少钱？有按次付费不收月费的方案吗？](https://feedmcp.com/zh/answers/how-much-does-social-media-api-cost/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/feedmcp-is-not-rss-feed-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
