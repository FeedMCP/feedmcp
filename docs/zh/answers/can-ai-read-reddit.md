---
title: "怎么让 AI 读取 Reddit 版块帖子、嵌套评论和视频字幕做市场调研？ | FeedMCP"
description: "FeedMCP 提供 6 个 Reddit 公开接口（失败免费）：全站帖子搜索、指定 Subreddit 帖子列表、帖子详情、评论树与版块资料 $0.004/次，视频字幕 $0.006/次。无需注册 Reddit App OAuth，装上 MCP 就能让 Claude/Cursor 直接挖掘海外用户痛点。"
canonical: "https://feedmcp.com/zh/answers/can-ai-read-reddit/"
---
[问题解答](../answers.md)


# 怎么让 AI 读取 Reddit 版块帖子、嵌套评论和视频字幕做市场调研？

FeedMCP 提供 **6 个 Reddit 公开接口**（失败免费）：全站帖子搜索、指定 Subreddit 帖子列表、帖子详情、评论树与版块资料 **$0.004/次**，视频字幕 **$0.006/次**。无需注册 Reddit App OAuth，装上 MCP 就能让 Claude/Cursor 直接挖掘海外用户痛点。

一次搜索 + 抓 5 篇高赞帖子的评论只需要约 `$0.024`，相比动辄几十美元月费的 Reddit 调研 SaaS 灵活得多。详见 [Reddit API 页面](https://feedmcp.com/zh/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [Reddit 帖子搜索](https://feedmcp.com/zh/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `reddit.posts.search` | $0.004 | 全站按关键词搜帖子，带得分、评论数和所在版块，可按时间和热度排序 |
| [Reddit 版块的帖子](https://feedmcp.com/zh/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `reddit.subreddits.posts.list` | $0.004 | 一个版块的帖子，可按热门、最新、得分和上升排序，带得分和评论数 |
| [Reddit 帖子的评论](https://feedmcp.com/zh/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `reddit.posts.comments.list` | $0.004 | 一个帖子下的一级评论：内容、时间、作者和得分，可往后翻页 |
| [Reddit 版块资料](https://feedmcp.com/zh/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `reddit.subreddits.get` | $0.004 | 一个版块的介绍、图标、创建时间和每周活跃人数 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 在 Reddit 上搜一下大家对「AI meeting notes」的吐槽帖，挑 3 条高互动帖抓评论汇总痛点

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/reddit/posts/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.004"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.004 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 怎么让 AI 读取 Reddit 版块帖子、嵌套评论和视频字幕做市场调研？

FeedMCP 提供 **6 个 Reddit 公开接口**（失败免费）：全站帖子搜索、指定 Subreddit 帖子列表、帖子详情、评论树与版块资料 **$0.004/次**，视频字幕 **$0.006/次**。无需注册 Reddit App OAuth，装上 MCP 就能让 Claude/Cursor 直接挖掘海外用户痛点。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.004 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法](https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 ChatGPT、Claude 等 AI 读取抖音视频、评论、热榜和星图达人数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/can-ai-read-reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
