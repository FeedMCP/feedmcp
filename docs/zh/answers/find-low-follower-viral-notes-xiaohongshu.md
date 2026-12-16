---
title: "怎么用 AI 和 API 批量找小红书「低粉爆文」和爆款选题？ | FeedMCP"
description: "通过 FeedMCP 的 xiaohongshu.notes.search（$0.04）按品类关键词搜高互动笔记，再配合 xiaohongshu.users.get（$0.03）或 xiaohongshu.pgy.notes.trending（$0.04，蒲公英内容广场热门笔记），AI 可以自动计算「赞藏数 "
canonical: "https://feedmcp.com/zh/answers/find-low-follower-viral-notes-xiaohongshu/"
---
[问题解答](../answers.md)


# 怎么用 AI 和 API 批量找小红书「低粉爆文」和爆款选题？

通过 FeedMCP 的 `xiaohongshu.notes.search`（**$0.04**）按品类关键词搜高互动笔记，再配合 `xiaohongshu.users.get`（**$0.03**）或 `xiaohongshu.pgy.notes.trending`（**$0.04**，蒲公英内容广场热门笔记），AI 可以自动计算「赞藏数 ÷ 粉丝数」快速筛出低粉爆文并拆解标题结构。

再顺手调用 `xiaohongshu.notes.comments.list` 抓爆文评论区，就能把「为什么爆 + 读者还在问什么」一次写成下周选题库。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [小红书笔记搜索](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.search` | $0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12） | 按关键词搜笔记，可按综合、最新、最多点赞排序，可限定发布时间 |
| [蒲公英内容广场热门笔记](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.pgy.notes.trending` | $0.06 | 蒲公英内容广场的热门笔记榜：小红书热门、产品种草、电商推广、蒲公英合作等 8 个榜，近 3–30 天，带阅读、点赞、收藏、评论数 |
| [小红书博主资料](https://feedmcp.com/zh/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.users.get` | $0.03 | 博主的昵称、小红书号、简介、头像，以及粉丝、关注、获赞与收藏数 |
| [小红书笔记评论](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.comments.list` | $0.03（自动选择备用线路时 $0.07 / $0.10） | 一篇笔记下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 搜一下小红书「宠物智能喂食器」高赞笔记，挑 3 篇粉丝少但互动高的笔记拆解封面和标题套路

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/xiaohongshu/notes/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.04"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.03 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 怎么用 AI 和 API 批量找小红书「低粉爆文」和爆款选题？

通过 FeedMCP 的 `xiaohongshu.notes.search`（**$0.04**）按品类关键词搜高互动笔记，再配合 `xiaohongshu.users.get`（**$0.03**）或 `xiaohongshu.pgy.notes.trending`（**$0.04**，蒲公英内容广场热门笔记），AI 可以自动计算「赞藏数 ÷ 粉丝数」快速筛出低粉爆文并拆解标题结构。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.03 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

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

网页版: https://feedmcp.com/zh/answers/find-low-follower-viral-notes-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
