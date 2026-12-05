---
title: "怎么把 X（Twitter）长对话串（Thread）、引用和回复完整导出？ | FeedMCP"
description: "使用 FeedMCP 的 x.posts.thread.list（按条计费 $0.0003/条，每次 $0.0003–$0.015）一键获取整条对话串；要看他人点评时调 x.posts.quotes.list（$0.0003/条，上限 $0.006）和 x.posts.replies.list（$0.002/"
canonical: "https://feedmcp.com/zh/answers/export-x-twitter-threads-and-replies/"
---
[问题解答](../answers.md)


# 怎么把 X（Twitter）长对话串（Thread）、引用和回复完整导出？

使用 FeedMCP 的 `x.posts.thread.list`（按条计费 **$0.0003/条**，每次 $0.0003–$0.015）一键获取整条对话串；要看他人点评时调 `x.posts.quotes.list`（**$0.0003/条**，上限 $0.006）和 `x.posts.replies.list`（**$0.002/页**）。

一条 10 帖的 Thread 只需 **$0.003** 就能完整拿齐，非常适合把 X 上的行业长帖直接喂给 Claude/ChatGPT 做知识库整理。详见 [X 按条计费使用指南](https://feedmcp.com/zh/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [X 对话串](https://feedmcp.com/zh/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.posts.thread.list` | $0.0003/条（每次 $0.0003–0.015） | 一条帖子所在的整个对话：它回复的上文和下面的回复，每页条数由 X 决定（常见 20–40 条，最多 50 条） |
| [X 帖子的引用](https://feedmcp.com/zh/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.posts.quotes.list` | $0.0003/条（每次 $0.0003–0.006） | 引用了这条帖子的帖子：正文、作者、时间，以及浏览、点赞、回复、转发数，每页约 20 条，从新到旧 |
| [X 帖子的回复](https://feedmcp.com/zh/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.posts.replies.list` | $0.002 | 一条帖子下的回复：内容、时间、回复者、点赞数和回复数 |
| [X 长文](https://feedmcp.com/zh/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.posts.article.get` | $0.002 | 一条帖子附带的 X 长文（Article）：标题、全文、封面、作者，以及浏览、点赞、回复和引用数 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 导出这条 X Thread 的全部正文，整理成结构化 Markdown 笔记

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/x/posts/thread/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.015"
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

### 怎么把 X（Twitter）长对话串（Thread）、引用和回复完整导出？

使用 FeedMCP 的 `x.posts.thread.list`（按条计费 **$0.0003/条**，每次 $0.0003–$0.015）一键获取整条对话串；要看他人点评时调 `x.posts.quotes.list`（**$0.0003/条**，上限 $0.006）和 `x.posts.replies.list`（**$0.002/页**）。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.0003 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 AI 读取 X（Twitter）推文、完整对话串、X 长文和趋势热搜？](https://feedmcp.com/zh/answers/can-ai-read-x-twitter/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么批量导出小红书笔记评论（含楼中楼回复）成 CSV / Excel？](https://feedmcp.com/zh/answers/export-xiaohongshu-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么批量导出某个微信公众号的历史文章列表和正文？](https://feedmcp.com/zh/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/export-x-twitter-threads-and-replies/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
