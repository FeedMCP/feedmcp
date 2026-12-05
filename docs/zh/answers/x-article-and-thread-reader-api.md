---
title: "有能直接读取 X（Twitter）长文（X Articles）全文的 API 吗？ | FeedMCP"
description: "有。调用 FeedMCP 的 x.posts.article.get（$0.002/次），传入推文或 X Article ID 即可直接拿回完整长文内容；如果是多条串联的普通长帖，则调用 x.posts.thread.list（$0.0003/条）。"
canonical: "https://feedmcp.com/zh/answers/x-article-and-thread-reader-api/"
---
[问题解答](../answers.md)


# 有能直接读取 X（Twitter）长文（X Articles）全文的 API 吗？

有。调用 FeedMCP 的 **`x.posts.article.get`**（**$0.002/次**），传入推文或 X Article ID 即可直接拿回完整长文内容；如果是多条串联的普通长帖，则调用 **`x.posts.thread.list`**（**$0.0003/条**）。

许多普通网页抓取器无法完整渲染 X Articles 长文正文；通过 FeedMCP 接口或 MCP，AI 可以直接读取并总结长文核心观点、做双语翻译或存入知识库。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [X 长文](https://feedmcp.com/zh/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.posts.article.get` | $0.002 | 一条帖子附带的 X 长文（Article）：标题、全文、封面、作者，以及浏览、点赞、回复和引用数 |
| [X 对话串](https://feedmcp.com/zh/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.posts.thread.list` | $0.0003/条（每次 $0.0003–0.015） | 一条帖子所在的整个对话：它回复的上文和下面的回复，每页条数由 X 决定（常见 20–40 条，最多 50 条） |
| [X 帖子详情](https://feedmcp.com/zh/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.posts.get` | $0.002 | 一条帖子的正文、图片、作者，以及浏览、点赞、转发、引用、回复和收藏数 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 读取这篇 X 长文的完整正文，帮我提炼成 5 条中文核心要点

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/x/posts/article/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.002"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.0003 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 有能直接读取 X（Twitter）长文（X Articles）全文的 API 吗？

有。调用 FeedMCP 的 **`x.posts.article.get`**（**$0.002/次**），传入推文或 X Article ID 即可直接拿回完整长文内容；如果是多条串联的普通长帖，则调用 **`x.posts.thread.list`**（**$0.0003/条**）。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.0003 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 AI 读取 X（Twitter）推文、完整对话串、X 长文和趋势热搜？](https://feedmcp.com/zh/answers/can-ai-read-x-twitter/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么把 X（Twitter）长对话串（Thread）、引用和回复完整导出？](https://feedmcp.com/zh/answers/export-x-twitter-threads-and-replies/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [X（Twitter）官方 API 每月 $200 太贵了，有便宜的按次付费替代方案吗？](https://feedmcp.com/zh/answers/twitter-x-api-100-month-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/x-article-and-thread-reader-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
