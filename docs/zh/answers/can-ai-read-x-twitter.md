---
title: "怎么让 AI 读取 X（Twitter）推文、完整对话串、X 长文和趋势热搜？ | FeedMCP"
description: "FeedMCP 提供 21 个 X（Twitter）接口。关键词搜索每页 $0.005。单条推文、回复、粉丝/关注、社区、列表和 X 长文全文每次 $0.002，趋势热搜每次 $0.009。引用、提及、完整对话串和账号搜索按返回条数计费，每条 $0.0003–$0.0004。"
canonical: "https://feedmcp.com/zh/answers/can-ai-read-x-twitter/"
---
[问题解答](../answers.md)


# 怎么让 AI 读取 X（Twitter）推文、完整对话串、X 长文和趋势热搜？

FeedMCP 提供 **21 个 X（Twitter）接口**。关键词搜索每页 **$0.005**。单条推文、回复、粉丝/关注、社区、列表和 **X 长文全文**每次 **$0.002**，趋势热搜每次 **$0.009**。引用、提及、完整对话串和账号搜索按返回条数计费，每条 **$0.0003–$0.0004**。

按条计费接口只按实际返回条数结算（带单次下限和上限），结果少时极省钱。配合 MCP 装入 Claude 或 Cursor，直接把推文链接丢给 AI 即可拉取整条 Thread 和长文做研究。详见 [X API 页面](https://feedmcp.com/zh/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [X 帖子搜索](https://feedmcp.com/zh/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.posts.search` | $0.005 | 按关键词搜帖子，可看热门或最新，带浏览、点赞、转发、回复和收藏数 |
| [X 对话串](https://feedmcp.com/zh/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.posts.thread.list` | $0.0003/条（每次 $0.0003–0.015） | 一条帖子所在的整个对话：它回复的上文和下面的回复，每页条数由 X 决定（常见 20–40 条，最多 50 条） |
| [X 长文](https://feedmcp.com/zh/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.posts.article.get` | $0.002 | 一条帖子附带的 X 长文（Article）：标题、全文、封面、作者，以及浏览、点赞、回复和引用数 |
| [X 热门趋势](https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.trends.list` | $0.009 | 一个国家（或全球）此刻的 X 热门趋势，按排名返回最多 10 条 |
| [X 帖子的引用](https://feedmcp.com/zh/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.posts.quotes.list` | $0.0003/条（每次 $0.0003–0.006） | 引用了这条帖子的帖子：正文、作者、时间，以及浏览、点赞、回复、转发数，每页约 20 条，从新到旧 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 把这条 X 推文的完整对话串和引用转发拉出来，帮我梳理大家的主要观点

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/x/trends/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.009"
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

### 怎么让 AI 读取 X（Twitter）推文、完整对话串、X 长文和趋势热搜？

FeedMCP 提供 **21 个 X（Twitter）接口**。关键词搜索每页 **$0.005**。单条推文、回复、粉丝/关注、社区、列表和 **X 长文全文**每次 **$0.002**，趋势热搜每次 **$0.009**。引用、提及、完整对话串和账号搜索按返回条数计费，每条 **$0.0003–$0.0004**。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.0003 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法](https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/can-ai-read-x-twitter/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
