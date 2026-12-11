---
title: "怎么让 AI 同时读取知乎问答、热榜和微博热搜、评论？ | FeedMCP"
description: "在 ChatGPT / Claude 中添加 https://api.feedmcp.com/mcp（OAuth 登录点「允许」、不用填 API Key）或在脚本中使用同一把 API Key，即可一次性调用 10 个知乎接口（全部 $0.002/次）和 8 个微博接口（基础接口 $0.002/次，微博搜索 $"
canonical: "https://feedmcp.com/zh/answers/can-ai-read-zhihu-and-weibo/"
---
[问题解答](../answers.md)


# 怎么让 AI 同时读取知乎问答、热榜和微博热搜、评论？

在 ChatGPT / Claude 中添加 `https://api.feedmcp.com/mcp`（**OAuth 登录点「允许」、不用填 API Key**）或在脚本中使用同一把 API Key，即可一次性调用 **10 个知乎接口**（全部 **$0.002/次**）和 **8 个微博接口**（基础接口 **$0.002/次**，微博搜索 **$0.003/次**），统一返回格式，监控知乎热榜/高赞回答与微博热搜/实时舆情评论。

知乎擅长深度行业评测和长尾决策问题，微博擅长突发舆情和品牌危机监测。把两者接进同一个 AI 工作流里，每天不到 `$0.05` 就能自动产出品牌口碑日报。详见 [知乎 API](https://feedmcp.com/zh/apis/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) 和 [微博 API](https://feedmcp.com/zh/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [知乎热榜](https://feedmcp.com/zh/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `zhihu.trends.list` | $0.002 | 知乎此刻的热榜问题和热度 |
| [知乎问题下的回答](https://feedmcp.com/zh/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `zhihu.questions.answers.list` | $0.002 | 一个问题下的回答：全文、作者、赞同、评论和收藏数，可按默认或时间排序 |
| [微博热搜榜](https://feedmcp.com/zh/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `weibo.trends.list` | $0.002 | 微博热搜榜此刻的前 50 条：排名、热度和标签，可按实时、社会、文娱、科技、生活、体育、游戏分类看 |
| [微博实时搜索](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `weibo.posts.search` | $0.003 | 按关键词搜最新的微博，可翻页 |
| [微博评论](https://feedmcp.com/zh/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `weibo.posts.comments.list` | $0.002 | 一条微博下的评论：内容、时间、评论者、点赞数，可翻页 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 对比一下今天微博热搜和知乎热榜前 10 的话题重合度，并抓一条相关高赞回答

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/weibo/trends/list" \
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

### 怎么让 AI 同时读取知乎问答、热榜和微博热搜、评论？

在 ChatGPT / Claude 中添加 `https://api.feedmcp.com/mcp`（**OAuth 登录点「允许」、不用填 API Key**）或在脚本中使用同一把 API Key，即可一次性调用 **10 个知乎接口**（全部 **$0.002/次**）和 **8 个微博接口**（基础接口 **$0.002/次**，微博搜索 **$0.003/次**），统一返回格式，监控知乎热榜/高赞回答与微博热搜/实时舆情评论。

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

网页版: https://feedmcp.com/zh/answers/can-ai-read-zhihu-and-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
