---
title: "有能查 Pinterest 图钉/画板和 Threads 公开帖子搜索的统一 API 吗？ | FeedMCP"
description: "有。FeedMCP 内置 3 个 Pinterest 接口（Pin 搜索、Pin 详情、画板列表，全部 $0.004/次）和 5 个 Threads 接口（帖子搜索、详情、回复、账号资料 $0.003/次，账号帖子列表 $0.004/次），共用同一把 Key 和统一返回格式。"
canonical: "https://feedmcp.com/zh/answers/pinterest-and-threads-data-api/"
---
[问题解答](../answers.md)


# 有能查 Pinterest 图钉/画板和 Threads 公开帖子搜索的统一 API 吗？

有。FeedMCP 内置 **3 个 Pinterest 接口**（Pin 搜索、Pin 详情、画板列表，全部 **$0.004/次**）和 **5 个 Threads 接口**（帖子搜索、详情、回复、账号资料 **$0.003/次**，账号帖子列表 **$0.004/次**），共用同一把 Key 和统一返回格式。

Pinterest 适合跨境家居/服饰/设计趋势选品，Threads 适合追踪欧美新消费和科技社区实时讨论，可一键接进 Claude/Cursor 做视觉与热点调研。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [Pinterest 搜索](https://feedmcp.com/zh/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `pinterest.pins.search` | $0.004 | 按关键词搜 Pin：标题、描述、图片和发布者，可往后翻页 |
| [Pinterest 画板里的 Pin](https://feedmcp.com/zh/apis/pinterest/boards/pins/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `pinterest.boards.pins.list` | $0.004 | 一个画板里的 Pin：标题、描述、图片、发布者和收藏数，可往后翻页 |
| [Threads 帖子搜索](https://feedmcp.com/zh/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `threads.posts.search` | $0.003 | 按关键词搜帖子，带点赞、回复、转发和引用数 |
| [Threads 帖子的回复](https://feedmcp.com/zh/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `threads.posts.replies.list` | $0.003 | 一条帖子下的第一批回复：内容、时间、回复者和点赞数 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 在 Pinterest 搜一下「minimalist desk setup」热门 Pin，同时看看 Threads 上大家最近在讨论什么桌搭好物

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/pinterest/pins/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.004"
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

### 有能查 Pinterest 图钉/画板和 Threads 公开帖子搜索的统一 API 吗？

有。FeedMCP 内置 **3 个 Pinterest 接口**（Pin 搜索、Pin 详情、画板列表，全部 **$0.004/次**）和 **5 个 Threads 接口**（帖子搜索、详情、回复、账号资料 **$0.003/次**，账号帖子列表 **$0.004/次**），共用同一把 Key 和统一返回格式。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.003 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [什么是抖音星图数据？有能查星图达人报价、粉丝画像和性价比的 API 吗？](https://feedmcp.com/zh/answers/what-is-douyin-xingtu-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [什么是小红书蒲公英数据？怎么用 API 查博主报价、粉丝质量和关键词指数？](https://feedmcp.com/zh/answers/what-is-xiaohongshu-pgy-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么通过 API 获取抖音巨量算数（Ocean Engine）关键词指数和人群画像？](https://feedmcp.com/zh/answers/ocean-engine-douyin-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 API 查微信指数、微信搜一搜联想词和公众号主体信息？](https://feedmcp.com/zh/answers/wechat-index-and-search-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 AI 和 API 批量找小红书「低粉爆文」和爆款选题？](https://feedmcp.com/zh/answers/find-low-follower-viral-notes-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用一套 API 同时监控竞品在 Meta、Google、TikTok 和 LinkedIn 投的广告？](https://feedmcp.com/zh/answers/track-competitor-ads-meta-google-tiktok-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/pinterest-and-threads-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
