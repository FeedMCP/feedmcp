---
title: "通过 API 获取公开社交媒体数据合规吗？有什么使用边界？ | FeedMCP"
description: "FeedMCP 只提供各平台无需登录即可公开访问的页面数据，用于市场研究、竞品分析、舆情口碑、内容策划和学术研究。FeedMCP 不提供任何登录态内容、私信、手机号或邮箱等个人联系方式，也不提供视频文件下载或刷量服务。"
canonical: "https://feedmcp.com/zh/answers/is-public-social-media-data-api-legal/"
---
[问题解答](../answers.md)


# 通过 API 获取公开社交媒体数据合规吗？有什么使用边界？

FeedMCP **只提供各平台无需登录即可公开访问的页面数据**，用于市场研究、竞品分析、舆情口碑、内容策划和学术研究。FeedMCP 不提供任何登录态内容、私信、手机号或邮箱等个人联系方式，也不提供视频文件下载或刷量服务。

使用公开数据时，调用方仍需确保自身下游用途符合所在地区法律、著作权规范与平台合理使用原则。你可以查阅公开的[可接受使用政策](https://feedmcp.com/zh/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)、[隐私政策](https://feedmcp.com/zh/privacy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)与[服务条款](https://feedmcp.com/zh/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)；FeedMCP 不会保存你取回的业务数据内容（幂等缓存 24 小时后自动清理）。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [TikTok 视频详情](https://feedmcp.com/zh/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.videos.get` | $0.002 | 一条视频的文案、话题、封面、时长、作者，以及播放、点赞、评论、分享、收藏数 |
| [小红书笔记详情](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.get` | $0.02 | 一篇笔记的标题、正文、话题、封面、作者，以及点赞、收藏、评论、分享数 |
| [YouTube 视频详情](https://feedmcp.com/zh/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `youtube.videos.get` | $0.002 | 一个视频的标题、简介、关键词、时长、频道，以及播放、点赞、评论数和发布时间 |
| [Reddit 帖子详情](https://feedmcp.com/zh/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `reddit.posts.get` | $0.004 | 一个帖子的标题、正文、作者、版块、得分、点赞比例和评论数 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 查一下小红书关于「露营帐篷」的公开笔记热度分布，不要包含任何个人隐私信息

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/tiktok/videos/get" \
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

### 通过 API 获取公开社交媒体数据合规吗？有什么使用边界？

FeedMCP **只提供各平台无需登录即可公开访问的页面数据**，用于市场研究、竞品分析、舆情口碑、内容策划和学术研究。FeedMCP 不提供任何登录态内容、私信、手机号或邮箱等个人联系方式，也不提供视频文件下载或刷量服务。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.002 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP 和 GitHub 上的 RSS 工具 feed-mcp 是同一个东西吗？](https://feedmcp.com/zh/answers/feedmcp-is-not-rss-feed-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [社媒数据 API 一般多少钱？有按次付费不收月费的方案吗？](https://feedmcp.com/zh/answers/how-much-does-social-media-api-cost/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [TikHub 有远程 MCP 服务吗？怎么让 Claude 或 Cursor 用统一格式调用抖音、小红书和 X 接口？](https://feedmcp.com/zh/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/is-public-social-media-data-api-legal/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
