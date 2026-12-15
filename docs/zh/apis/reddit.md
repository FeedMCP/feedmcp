---
title: "Reddit API：6 个接口，按次付费 | FeedMCP"
description: "Reddit 数据接口：内容、评论、账号和搜索，每次 $0.004 起，失败不收费，不需要 Reddit 账号。"
canonical: "https://feedmcp.com/zh/apis/reddit/"
---
[数据接口](../apis.md) / Reddit


# Reddit 数据 API

通过统一第三方 REST API 和远程 MCP 调用 6 个 Reddit 公开数据接口，覆盖内容、评论、账号和搜索，每次 **$0.004 起**，纯按次付费（无月费）、**失败不收费**。不需要 Reddit 账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 6 个接口

### 内容（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Reddit 帖子搜索](https://feedmcp.com/zh/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 全站按关键词搜帖子，带得分、评论数和所在版块，可按时间和热度排序 | $0.004 |
| [Reddit 版块的帖子](https://feedmcp.com/zh/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个版块的帖子，可按热门、最新、得分和上升排序，带得分和评论数 | $0.004 |
| [Reddit 帖子详情](https://feedmcp.com/zh/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个帖子的标题、正文、作者、版块、得分、点赞比例和评论数 | $0.004 |

### 评论（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Reddit 帖子的评论](https://feedmcp.com/zh/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个帖子下的一级评论：内容、时间、作者和得分，可往后翻页 | $0.004 |

### 账号（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Reddit 版块资料](https://feedmcp.com/zh/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个版块的介绍、图标、创建时间和每周活跃人数 | $0.004 |

### 字幕（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Reddit 视频字幕](https://feedmcp.com/zh/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | Reddit 帖子里的视频说了什么，全文；用 Reddit 给自己托管的视频生成的字幕 | $0.006 |

## 一个典型用法和它的花费

取一条 Reddit 内容下面的一页评论（条数由平台决定，一般 10–40 条）：每页 $0.004，翻几页付几次。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Reddit MCP 专属接入页](https://feedmcp.com/zh/mcp/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这条 Reddit 内容下面大家在吐槽什么，按点赞排前 20 条」
- 「这个 Reddit 账号最近 10 条内容的数据怎么样」
- 「在 Reddit 上搜一下露营装备，挑互动最高的 10 条」

## 常见问题

### Reddit 接口多少钱？

每次 $0.004 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 Reddit 账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

版块用 r/ 后面的名字（不带 r/）；帖子用帖子链接，或者链接 /comments/ 后面那串短 ID。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 Reddit？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条 Reddit 内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [官方 API 价格与限制：Reddit 官方 API 收费吗（2026）？100 QPM 免费条件、$0.24/千次商业规则与限制解析](https://feedmcp.com/zh/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [对比：2026 海外六大社媒托管 MCP 对比：FeedMCP vs SocialAPI、SocialCrawl、SocialTap 与 Apify](https://feedmcp.com/zh/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：Reddit API Python 教程（2026）：按次自助关键词搜索、版块热帖与评论监控](https://feedmcp.com/zh/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么让 AI 读取 Reddit 版块帖子、嵌套评论和视频字幕做市场调研？](https://feedmcp.com/zh/answers/can-ai-read-reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [GummySearch 太贵或 Reddit API 申请麻烦，怎么低成本挖 Reddit 用户痛点？](https://feedmcp.com/zh/answers/reddit-api-gummysearch-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [云服务器跑 youtube-transcript-api 被封 IP 了怎么办？](https://feedmcp.com/zh/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 AI + MCP 对 TikTok、小红书、抖音、Reddit 评论做批量舆情和痛点分析？](https://feedmcp.com/zh/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [不用填 API Key，怎么用 OAuth 远程 MCP 让 Claude 和 ChatGPT 直接查 Reddit、X、YouTube 与 LinkedIn 实时数据？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/reddit/](https://feedmcp.com/zh/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
