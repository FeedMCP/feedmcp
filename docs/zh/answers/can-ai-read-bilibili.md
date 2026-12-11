---
title: "怎么让 AI 读取 B站视频信息、评论、UP 主作品和热门榜？ | FeedMCP"
description: "在 ChatGPT / Claude 中添加 FeedMCP 远程 MCP（https://api.feedmcp.com/mcp，OAuth 登录点「允许」、不用填 API Key）或在 Cursor / DeepSeek 中配置同一地址，即可调用 8 个 B站公开接口：视频详情、评论、楼中楼回复、UP 主"
canonical: "https://feedmcp.com/zh/answers/can-ai-read-bilibili/"
---
[问题解答](../answers.md)


# 怎么让 AI 读取 B站视频信息、评论、UP 主作品和热门榜？

在 ChatGPT / Claude 中添加 FeedMCP 远程 MCP（`https://api.feedmcp.com/mcp`，**OAuth 登录点「允许」、不用填 API Key**）或在 Cursor / DeepSeek 中配置同一地址，即可调用 **8 个 B站公开接口**：视频详情、评论、楼中楼回复、UP 主资料、UP 主视频列表、账号搜索和热门榜均为 **$0.002/次**，视频关键词搜索 **$0.003/次**，失败不收费，无需处理 B站 WBI 签名或 Cookie 412 风控。

支持直接传入 BV 号（如 `BV1xx411c7mD`）查询视频和评论区，非常适合数码评测、游戏、二次元和知识区的内容选题与舆情分析。详见 [B 站 API](https://feedmcp.com/zh/apis/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [B 站视频详情](https://feedmcp.com/zh/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `bilibili.videos.get` | $0.002 | 一个视频的标题、简介、封面、时长、UP 主，以及播放、点赞、投币、收藏、弹幕、评论数 |
| [B 站视频评论](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `bilibili.videos.comments.list` | $0.002 | 一个视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [B 站视频搜索](https://feedmcp.com/zh/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `bilibili.videos.search` | $0.003 | 按关键词搜视频，可按综合、最多播放、最新发布排序 |
| [B 站热搜](https://feedmcp.com/zh/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `bilibili.trends.list` | $0.002 | B 站此刻的热门搜索词 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 帮我看一下 B 站今天热门榜前 15，再查一下这条 BV 视频下面高赞评论都在讨论什么

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/bilibili/trends/list" \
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

### 怎么让 AI 读取 B站视频信息、评论、UP 主作品和热门榜？

在 ChatGPT / Claude 中添加 FeedMCP 远程 MCP（`https://api.feedmcp.com/mcp`，**OAuth 登录点「允许」、不用填 API Key**）或在 Cursor / DeepSeek 中配置同一地址，即可调用 **8 个 B站公开接口**：视频详情、评论、楼中楼回复、UP 主资料、UP 主视频列表、账号搜索和热门榜均为 **$0.002/次**，视频关键词搜索 **$0.003/次**，失败不收费，无需处理 B站 WBI 签名或 Cookie 412 风控。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.002 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法](https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 ChatGPT、Claude 等 AI 读取抖音视频、评论、热榜和星图达人数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/can-ai-read-bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
