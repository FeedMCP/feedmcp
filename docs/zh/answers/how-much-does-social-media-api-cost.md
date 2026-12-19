---
title: "社媒数据 API 一般多少钱？有按次付费不收月费的方案吗？ | FeedMCP"
description: "FeedMCP 采用纯按次付费、无月费订阅模式，余额永不过期。194 个接口单次价格从 $0.0005 起（大多数海外平台及抖音/微博/知乎/B 站基础接口为 $0.003/次，小红书和微信接口为 $0.03/次），并且所有失败、超时或对象不存在的调用全部免费。"
canonical: "https://feedmcp.com/zh/answers/how-much-does-social-media-api-cost/"
---
[问题解答](../answers.md)


# 社媒数据 API 一般多少钱？有按次付费不收月费的方案吗？

FeedMCP 采用**纯按次付费、无月费订阅**模式，余额永不过期。194 个接口单次价格从 **$0.0005 起**（大多数海外平台及抖音/微博/知乎/B 站基础接口为 **$0.003/次**，小红书和微信接口为 **$0.03/次**），并且所有失败、超时或对象不存在的调用全部免费。

新用户用邮箱注册即送 **$0.10 免费试用额度**（无需绑卡），足够调 33 次 `$0.003` 接口或 3 次 `$0.03` 接口。你还可以给每把 API Key 设置总花费上限，并在请求头传 `X-Max-Price` 限制单次最高价格，彻底避免脚本或 AI 循环花超。完整价格表见 [定价页](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) 或机器可读的 `/prices.json`。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [X 帖子的引用](https://feedmcp.com/zh/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.posts.quotes.list` | $0.0005/条（每次 $0.0005–0.01） | 引用了这条帖子的帖子：正文、作者、时间，以及浏览、点赞、回复、转发数，每页约 20 条，从新到旧 |
| [TikTok 视频评论](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.comments.list` | $0.003 | 一条视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [抖音作品评论](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.videos.comments.list` | $0.003 | 一个作品下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [小红书笔记评论](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.comments.list` | $0.03（自动选择备用线路时 $0.07 / $0.10） | 一篇笔记下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [公众号文章全文](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_mp.articles.get` | $0.03（自动选择备用线路时 $0.05 / $0.06 / $0.08） | 一篇公众号文章的标题、公众号、作者、发布时间、封面、摘要和正文 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 先免费查一下抓取 100 条 TikTok 评论和 20 条小红书评论分别要花多少钱

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/tiktok/videos/comments/list?id=7700200904678559006" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.003"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.0005 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 社媒数据 API 一般多少钱？有按次付费不收月费的方案吗？

FeedMCP 采用**纯按次付费、无月费订阅**模式，余额永不过期。194 个接口单次价格从 **$0.0005 起**（大多数海外平台及抖音/微博/知乎/B 站基础接口为 **$0.003/次**，小红书和微信接口为 **$0.03/次**），并且所有失败、超时或对象不存在的调用全部免费。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.0005 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP 和 GitHub 上的 RSS 工具 feed-mcp 是同一个东西吗？](https://feedmcp.com/zh/answers/feedmcp-is-not-rss-feed-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [通过 API 获取公开社交媒体数据合规吗？有什么使用边界？](https://feedmcp.com/zh/answers/is-public-social-media-data-api-legal/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/how-much-does-social-media-api-cost/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
