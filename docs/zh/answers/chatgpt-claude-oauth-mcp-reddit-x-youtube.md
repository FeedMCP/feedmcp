---
title: "不用填 API Key，怎么用 OAuth 远程 MCP 让 Claude 和 ChatGPT 直接查 Reddit、X、YouTube 与 LinkedIn 实时数据？ | FeedMCP"
description: "在 Claude（网页版 / Desktop）或 ChatGPT 的自定义连接器中填入托管地址 https://api.feedmcp.com/mcp，选择 OAuth 登录并在浏览器点「允许」（免复制 API Key、免本地跑爬虫或配浏览器 Cookie），即可用 4 个精简工具实时查询 Reddit、X（"
canonical: "https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/"
---
[问题解答](../answers.md)


# 不用填 API Key，怎么用 OAuth 远程 MCP 让 Claude 和 ChatGPT 直接查 Reddit、X、YouTube 与 LinkedIn 实时数据？

在 Claude（网页版 / Desktop）或 ChatGPT 的自定义连接器中填入托管地址 **`https://api.feedmcp.com/mcp`**，选择 **OAuth 登录并在浏览器点「允许」**（免复制 API Key、免本地跑爬虫或配浏览器 Cookie），即可用 4 个精简工具实时查询 **Reddit、X（Twitter）、YouTube、LinkedIn、TikTok、Instagram** 及四大广告库公开数据。新邮箱自动获赠 **$0.10 免费额度**，失败调用不扣费。

相比把 6 个单平台 MCP 分别挂进客户端导致上百个工具定义撑爆上下文，FeedMCP 通过 RFC 9728 OAuth 2.1 动态客户端注册与 4 个元工具统一调度 21 个平台的 193 个归一化接口；如果你同时在用 Claude Code、Cursor 或 Python 脚本，也可以在控制台创建带花费上限（Spend Cap）的 API Key 共用同一账户余额。详见 [远程 MCP 总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) 与 [4 工具 MCP 参考](https://feedmcp.com/zh/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [Reddit 帖子搜索](https://feedmcp.com/zh/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `reddit.posts.search` | $0.004 | 全站按关键词搜帖子，带得分、评论数和所在版块，可按时间和热度排序 |
| [Reddit 版块的帖子](https://feedmcp.com/zh/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `reddit.subreddits.posts.list` | $0.004 | 一个版块的帖子，可按热门、最新、得分和上升排序，带得分和评论数 |
| [X 对话串](https://feedmcp.com/zh/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.posts.thread.list` | $0.0003/条（每次 $0.0003–0.015） | 一条帖子所在的整个对话：它回复的上文和下面的回复，每页条数由 X 决定（常见 20–40 条，最多 50 条） |
| [X 热门趋势](https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.trends.list` | $0.009 | 一个国家（或全球）此刻的 X 热门趋势，按排名返回最多 10 条 |
| [YouTube 视频字幕](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `youtube.videos.transcript.get` | $0.006 | YouTube 视频的字幕全文和带时间的分段，可选语言；用平台自带字幕，不限视频长度 |
| [LinkedIn 广告搜索](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `linkedin.ads.search` | $0.004 | 按关键词或公司搜 LinkedIn 广告库：广告主、文案、标题、图片视频、广告类型和出资方，每页 24 条；可按国家筛选 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 在 Reddit 的 r/SaaS 和 X 上搜一下大家最近对某竞品的吐槽，再拉取他们最新 YouTube 测评视频的字幕和 LinkedIn 在投广告做一份对比简报

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/reddit/posts/search?keyword=mcp+server" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.004"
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

### 不用填 API Key，怎么用 OAuth 远程 MCP 让 Claude 和 ChatGPT 直接查 Reddit、X、YouTube 与 LinkedIn 实时数据？

在 Claude（网页版 / Desktop）或 ChatGPT 的自定义连接器中填入托管地址 **`https://api.feedmcp.com/mcp`**，选择 **OAuth 登录并在浏览器点「允许」**（免复制 API Key、免本地跑爬虫或配浏览器 Cookie），即可用 4 个精简工具实时查询 **Reddit、X（Twitter）、YouTube、LinkedIn、TikTok、Instagram** 及四大广告库公开数据。新邮箱自动获赠 **$0.10 免费额度**，失败调用不扣费。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.0003 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

### OAuth 登录和 API Key 可以混用吗？怎么限制 AI 的花费？

可以，两者共用同一个预充值余额。OAuth 授权可在控制台随时一键吊销；给 Cursor、Claude Code 或自动化 Agent 用时，建议单独建一把设好花费上限（Spend Cap）的 Key，并在每次调用时传入 `max_price` 限定单次上限。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法](https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
