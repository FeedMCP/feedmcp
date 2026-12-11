---
title: "怎么让 ChatGPT、Claude 等 AI 读取抖音视频、评论、热榜和星图达人数据（支持 OAuth 免 Key）？ | FeedMCP"
description: "将 FeedMCP 远程 MCP（https://api.feedmcp.com/mcp）接入 ChatGPT / Claude（支持 OAuth 2.1 免 Key 登录点「允许」） 或 Cursor、DeepSeek、WorkBuddy 后，AI 可直接调用 29 个抖音接口：视频详情/评论/楼中楼/热榜"
canonical: "https://feedmcp.com/zh/answers/can-ai-read-douyin/"
---
[问题解答](../answers.md)


# 怎么让 ChatGPT、Claude 等 AI 读取抖音视频、评论、热榜和星图达人数据（支持 OAuth 免 Key）？

将 FeedMCP 远程 MCP（`https://api.feedmcp.com/mcp`）接入 **ChatGPT / Claude（支持 OAuth 2.1 免 Key 登录点「允许」）** 或 Cursor、DeepSeek、WorkBuddy 后，AI 可直接调用 **29 个抖音接口**：视频详情/评论/楼中楼/热榜/账号资料每次仅 **$0.002**，关键词搜视频 **$0.02**，星图达人与巨量算数指数 **$0.002–$0.04**，无需抖音账号和 `a_bogus` 签名，失败不收费。

所有抖音接口都使用统一的 `post`、`comment`、`account`、`trend` 返回格式，和 TikTok、小红书字段完全一致，方便 AI 一次性做跨平台对比。零代码 OAuth 接法见 [ChatGPT/Claude OAuth 接入小红书与抖音](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)，全部接口见 [抖音 API 页面](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [抖音热榜](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.trends.list` | $0.002 | 抖音热榜此刻的热点词：排名、热度和标签 |
| [抖音作品详情](https://feedmcp.com/zh/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.videos.get` | $0.002 | 一个作品的文案、话题、封面、时长、作者，以及播放、点赞、评论、分享、收藏数 |
| [抖音作品评论](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.videos.comments.list` | $0.002 | 一个作品下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [抖音视频搜索](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.videos.search` | $0.02 | 按关键词搜视频，可按综合、最多点赞、最新发布排序，可限定发布时间 |
| [星图达人报价](https://feedmcp.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.xingtu.creators.rates.get` | $0.04 | 一个达人在星图上每种合作的报价：植入视频、定制视频、短剧、共创等，含原价和结算方式（人民币） |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 拉一下今天抖音热榜前 20，再挑出和消费品相关的 3 条看下热门评论

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/douyin/trends/list" \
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

### 怎么让 ChatGPT、Claude 等 AI 读取抖音视频、评论、热榜和星图达人数据（支持 OAuth 免 Key）？

将 FeedMCP 远程 MCP（`https://api.feedmcp.com/mcp`）接入 **ChatGPT / Claude（支持 OAuth 2.1 免 Key 登录点「允许」）** 或 Cursor、DeepSeek、WorkBuddy 后，AI 可直接调用 **29 个抖音接口**：视频详情/评论/楼中楼/热榜/账号资料每次仅 **$0.002**，关键词搜视频 **$0.02**，星图达人与巨量算数指数 **$0.002–$0.04**，无需抖音账号和 `a_bogus` 签名，失败不收费。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.002 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法](https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
