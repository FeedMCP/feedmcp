---
title: "LinkedIn API：8 个接口，按次付费 | FeedMCP"
description: "LinkedIn 数据接口：内容、账号、广告和搜索，每次 $0.004 起，失败不收费，不需要 LinkedIn 账号。"
canonical: "https://feedmcp.com/zh/apis/linkedin/"
---
[数据接口](../apis.md) / LinkedIn


# LinkedIn 数据 API

通过统一第三方 REST API 和远程 MCP 调用 8 个 LinkedIn 公开数据接口，覆盖内容、账号、广告和搜索，每次 **$0.004 起**，纯按次付费（无月费）、**失败不收费**。不需要 LinkedIn 账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 8 个接口

### 内容（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [LinkedIn 帖子搜索](https://feedmcp.com/zh/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词找公开帖子，带作者、时间、点赞和评论数；结果来自搜索引擎收录的 LinkedIn 页面 | $0.004 |
| [LinkedIn 帖子详情](https://feedmcp.com/zh/apis/linkedin/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条公开帖子的正文、作者、时间、点赞和评论数；视频帖带字幕 | $0.004 |
| [LinkedIn 公司发的帖子](https://feedmcp.com/zh/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 公司主页最近发的帖子：正文、时间和链接，每页 10 条，可往后翻页 | $0.004 |

### 账号（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [LinkedIn 个人资料](https://feedmcp.com/zh/apis/linkedin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个人的公开资料：名字、头像、地区、简介、关注人数，以及工作经历和教育 | $0.004 |
| [LinkedIn 公司主页](https://feedmcp.com/zh/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 公司的介绍、行业、规模、总部、官网、关注人数和员工数 | $0.004 |

### 广告（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [LinkedIn 广告搜索](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词或公司搜 LinkedIn 广告库：广告主、文案、标题、图片视频、广告类型和出资方，每页 24 条；可按国家筛选 | $0.004 |
| [LinkedIn 广告详情](https://feedmcp.com/zh/apis/linkedin/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | LinkedIn 广告库里的一条广告：广告主、文案、标题、图片视频、落地页、广告类型、出资方，以及有的话投放日期和展示量 | $0.004 |

### 字幕（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [LinkedIn 视频字幕](https://feedmcp.com/zh/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | LinkedIn 帖子里的视频说了什么，全文；只在 LinkedIn 自己给视频生成了字幕时才有 | $0.006 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [LinkedIn MCP 专属接入页](https://feedmcp.com/zh/mcp/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「把这条 LinkedIn 内容的数据整理成一张表」
- 「这个 LinkedIn 账号最近 10 条内容的数据怎么样」
- 「在 LinkedIn 上搜一下露营装备，挑互动最高的 10 条」

## 常见问题

### LinkedIn 接口多少钱？

每次 $0.004 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 LinkedIn 账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

个人用主页链接 /in/ 后面那一串，公司用 /company/ 后面那一串；帖子用帖子链接，或者帖子 ID（activity 后面的数字）。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 LinkedIn？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条 LinkedIn 内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [对比：2026 海外六大社媒托管 MCP 对比：FeedMCP vs SocialAPI、SocialCrawl、SocialTap 与 Apify](https://feedmcp.com/zh/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：LinkedIn 公开数据与广告库 API Python 教程（2026）：免登录、免 Cookie 合规采集](https://feedmcp.com/zh/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 API 导出 Meta、Google、LinkedIn 和 TikTok 广告库素材？](https://feedmcp.com/zh/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [云服务器跑 youtube-transcript-api 被封 IP 了怎么办？](https://feedmcp.com/zh/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [不需要 LinkedIn 登录或高价企业授权，怎么通过 API 获取公开帖子、公司页和广告？](https://feedmcp.com/zh/answers/linkedin-public-data-api-without-login/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用一套 API 同时监控竞品在 Meta、Google、TikTok 和 LinkedIn 投的广告？](https://feedmcp.com/zh/answers/track-competitor-ads-meta-google-tiktok-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [不用填 API Key，怎么用 OAuth 远程 MCP 让 Claude 和 ChatGPT 直接查 Reddit、X、YouTube 与 LinkedIn 实时数据？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/linkedin/](https://feedmcp.com/zh/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
