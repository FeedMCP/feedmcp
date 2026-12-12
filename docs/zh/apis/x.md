---
title: "X（Twitter）API 接口（2026）：21 个接口，$0.0003/条起 | FeedMCP"
description: "按需付费的 X（Twitter）公开数据接口：21 个端点覆盖推文搜索（$0.005/页）、对话串、长文、视频字幕、引用提及与趋势，按条 $0.0003 起，失败不收费，送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/x/"
---
[数据接口](../apis.md) / X（Twitter）


# X（Twitter）数据 API

通过统一第三方 REST API 和远程 MCP 调用 21 个 X（Twitter）公开数据接口，覆盖内容、评论、账号、搜索和热榜，每次 **$0.0003 起**，纯按次付费（无月费）、**失败不收费**。不需要 X（Twitter）账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 21 个接口

### 内容（9）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [X 帖子搜索](https://feedmcp.com/zh/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜帖子，可看热门或最新，带浏览、点赞、转发、回复和收藏数 | $0.005 |
| [X 帖子详情](https://feedmcp.com/zh/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条帖子的正文、图片、作者，以及浏览、点赞、转发、引用、回复和收藏数 | $0.002 |
| [X 账号的帖子](https://feedmcp.com/zh/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个账号发过的帖子，从新到旧，带互动数，可翻页 | $0.002 |
| [X 社区的帖子](https://feedmcp.com/zh/apis/x/communities/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个社区里的帖子，按热门或最新，带浏览、点赞、回复、转发和引用数，可往后翻页 | $0.002 |
| [X 列表的帖子](https://feedmcp.com/zh/apis/x/lists/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个列表（List）里所有成员发的帖子，从新到旧，每页约 100 条，可往后翻页 | $0.002 |
| [X 帖子的引用](https://feedmcp.com/zh/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 引用了这条帖子的帖子：正文、作者、时间，以及浏览、点赞、回复、转发数，每页约 20 条，从新到旧 | $0.0003/条（每次 $0.0003–0.006） |
| [X 账号被提及](https://feedmcp.com/zh/apis/x/users/mentions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 提到这个账号的帖子：正文、作者、时间和互动数，每页约 20 条，从新到旧 | $0.0003/条（每次 $0.0003–0.006） |
| [X 对话串](https://feedmcp.com/zh/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条帖子所在的整个对话：它回复的上文和下面的回复，每页条数由 X 决定（常见 20–40 条，最多 50 条） | $0.0003/条（每次 $0.0003–0.015） |
| [X 长文](https://feedmcp.com/zh/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条帖子附带的 X 长文（Article）：标题、全文、封面、作者，以及浏览、点赞、回复和引用数 | $0.002 |

### 评论（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [X 帖子的回复](https://feedmcp.com/zh/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条帖子下的回复：内容、时间、回复者、点赞数和回复数 | $0.002 |

### 账号（9）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [X 账号资料](https://feedmcp.com/zh/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 账号的名字、用户名、简介、头像、网站、认证类型，以及粉丝、关注和发帖数 | $0.002 |
| [X 账号的粉丝](https://feedmcp.com/zh/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 关注这个账号的人：用户名、名字、简介、头像、认证，以及他们的粉丝数和关注数，每页约 70 个，从新到旧 | $0.002 |
| [X 账号的关注](https://feedmcp.com/zh/apis/x/users/following/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 这个账号关注的人：用户名、名字、简介、头像、粉丝数和发帖数，每页约 70 个 | $0.002 |
| [X 帖子的转发者](https://feedmcp.com/zh/apis/x/posts/retweeters/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 转发了这条帖子的账号：用户名、名字、粉丝数和发帖数，可往后翻页 | $0.002 |
| [X 社区资料](https://feedmcp.com/zh/apis/x/communities/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个 X 社区的名字、介绍、横幅、主题、成员数和社区规则 | $0.002 |
| [X 社区成员](https://feedmcp.com/zh/apis/x/communities/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个社区的成员（第一批，约 20 个）：用户名、名字、头像、认证 | $0.002 |
| [X 列表的成员](https://feedmcp.com/zh/apis/x/lists/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个列表里收了哪些账号：用户名、名字、简介、粉丝数和发帖数，每页约 20 个 | $0.002 |
| [X 列表的关注者](https://feedmcp.com/zh/apis/x/lists/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 关注了这个列表的账号：用户名、名字、粉丝数和发帖数，每页约 20 个 | $0.002 |
| [X 账号搜索](https://feedmcp.com/zh/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词找 X 账号：用户名、名字、简介、头像、认证、粉丝数和发帖数，每页约 20 个 | $0.0004/条（每次 $0.0004–0.008） |

### 字幕（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [X 视频字幕](https://feedmcp.com/zh/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | X 帖子里的视频说了什么，全文；AI 转写，只做 2 分钟以内的视频 | $0.006 |

### 热榜（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [X 热门趋势](https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个国家（或全球）此刻的 X 热门趋势，按排名返回最多 10 条 | $0.009 |

## 一个典型用法和它的花费

取一条 X（Twitter）内容下面的一页评论（条数由平台决定，一般 10–40 条）：每页 $0.002，翻几页付几次。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [X（Twitter） MCP 专属接入页](https://feedmcp.com/zh/mcp/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这条 X（Twitter）内容下面大家在吐槽什么，按点赞排前 20 条」
- 「这个 X（Twitter）账号最近 10 条内容的数据怎么样」
- 「X（Twitter）现在的热榜前 10 是什么」

## 常见问题

### X（Twitter）接口多少钱？

每次 $0.0003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 X（Twitter）账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

帖子 ID 是链接 /status/ 后面的数字；账号用用户名（@ 后面那一串，不带 @）。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 X（Twitter）？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条 X（Twitter）内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [官方 API 价格与限制：X（Twitter）官方 API 收费标准（2026）：按量单价 $0.005/条与旧套餐变动全解析](https://feedmcp.com/zh/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [对比：X（Twitter）官方 API 价格对比（2026）：官方按资源计费与 FeedMCP 按次计费](https://feedmcp.com/zh/compare/x-twitter-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [对比：2026 海外六大社媒托管 MCP 对比：FeedMCP vs SocialAPI、SocialCrawl、SocialTap 与 Apify](https://feedmcp.com/zh/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：X（Twitter）按条计费省钱指南：如何以 $0.0003/条 搭建低成本监控流](https://feedmcp.com/zh/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么让 AI 读取 X（Twitter）推文、完整对话串、X 长文和趋势热搜？](https://feedmcp.com/zh/answers/can-ai-read-x-twitter/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么把 X（Twitter）长对话串（Thread）、引用和回复完整导出？](https://feedmcp.com/zh/answers/export-x-twitter-threads-and-replies/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [X（Twitter）官方 API 每月 $200 太贵了，有便宜的按次付费替代方案吗？](https://feedmcp.com/zh/answers/twitter-x-api-100-month-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/x/](https://feedmcp.com/zh/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
