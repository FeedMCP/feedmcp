---
title: "TikTok API：19 个接口，按次付费 | FeedMCP"
description: "TikTok 数据接口：内容、评论、账号、广告、商品、搜索和热榜，每次 $0.003 起，失败不收费，不需要 TikTok 账号。"
canonical: "https://feedmcp.com/zh/apis/tiktok/"
---
[数据接口](../apis.md) / TikTok


# TikTok 数据 API

通过统一第三方 REST API 和远程 MCP 调用 19 个 TikTok 公开数据接口，覆盖内容、评论、账号、广告、商品、搜索和热榜，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要 TikTok 账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 19 个接口

### 内容（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [TikTok 视频搜索](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜视频，可按相关度或最多点赞排序，可限定发布时间和地区 | $0.003 |
| [TikTok 视频详情](https://feedmcp.com/zh/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条视频的文案、话题、封面、时长、作者，以及播放、点赞、评论、分享、收藏数 | $0.003 |
| [TikTok 账号的视频](https://feedmcp.com/zh/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个账号发过的视频，从新到旧，可翻页 | $0.003 |

### 评论（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [TikTok 视频评论](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 |
| [TikTok 评论的回复](https://feedmcp.com/zh/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条 TikTok 评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 |

### 账号（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [TikTok 账号资料](https://feedmcp.com/zh/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 账号的昵称、用户名、简介、头像、认证，以及粉丝、关注、作品和获赞数 | $0.003 |
| [TikTok 账号搜索](https://feedmcp.com/zh/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词找 TikTok 账号：用户名、昵称、简介、头像、认证，以及粉丝、关注、作品和获赞数，每页 20 个 | $0.003 |

### 广告（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [TikTok 广告搜索](https://feedmcp.com/zh/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词或广告主名字搜 TikTok 公开广告库（在欧洲投放的广告）：广告主、文案、视频、首次和最近投放日期、触达人数区间，每页 12 条 | $0.006 |
| [TikTok 广告详情](https://feedmcp.com/zh/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | TikTok 广告库里的一条广告：广告主、视频、封面、投放的国家、首次和最近投放日期、触达人数区间 | $0.006 |

### 字幕（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [TikTok 视频字幕](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | TikTok 视频说了什么：全文和带时间的分段；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） | $0.006 |

### 商品（8）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [TikTok Shop 商品搜索](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜 TikTok Shop 的商品：标题、价格、评分、评价数、销量、店铺和主图，可选国家，可往后翻页 | $0.006 |
| [TikTok Shop 商品详情](https://feedmcp.com/zh/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个 TikTok Shop 商品的标题、描述、图片、价格、原价、各规格的价格和库存、销量、评分、评价数、类目，以及店铺的评分、粉丝数和总销量 | $0.006 |
| [TikTok Shop 商品评价](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个商品的买家评价：内容、星级、时间、买的规格、图片，以及是否已验证购买，每页约 10 条，可往后翻页 | $0.006 |
| [TikTok Shop 店铺的商品](https://feedmcp.com/zh/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个店铺在卖的商品：标题、价格、评分、评价数、销量和主图，可按销量或上新排序，每页 20 条 | $0.006 |
| [TikTok Shop 热销榜](https://feedmcp.com/zh/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个国家站的热销商品，按累计销量从高到低，一次给整张榜（最多 50 个）：名次、标题、价格、原价、销量、评分、评价数、店铺和主图，支持墨西哥、日本和东南亚 6 国 | $0.003 |
| [TikTok Shop 类目商品](https://feedmcp.com/zh/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个 TikTok Shop 类目下的商品：标题、价格、原价、销量、评分、评价数、店铺和主图，可选国家站，每页 10–20 个，可往后翻页 | $0.003 |
| [TikTok Shop 类目表](https://feedmcp.com/zh/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | TikTok Shop 的全部一级和二级类目，约 240 个：编号、英文名、上级类目、链接和图片，编号可以直接传给类目商品接口，各国家站通用 | $0.003 |
| [TikTok Shop 带货达人](https://feedmcp.com/zh/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个 TikTok 达人的带货数据：粉丝数、橱窗里的商品数、累计卖出的件数、平均播放、带货类目和简介 | $0.003 |

### 热榜（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [TikTok 热门搜索](https://feedmcp.com/zh/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | TikTok 今天的热门搜索词 | $0.003 |

## 一个典型用法和它的花费

取一条 TikTok 内容下面的前 100 条评论：每页 20 条，翻 5 页，5 × $0.003 = **$0.015**。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [TikTok MCP 专属接入页](https://feedmcp.com/zh/mcp/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这条 TikTok 内容下面大家在吐槽什么，按点赞排前 20 条」
- 「这个 TikTok 账号最近 10 条内容的数据怎么样」
- 「TikTok 现在的热榜前 10 是什么」

## 常见问题

### TikTok 接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 TikTok 账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

视频 ID 是视频链接 /video/ 后面的数字；账号用用户名（@ 后面那一串，不带 @）；TikTok Shop 商品用商品链接 /pdp/ 后面的数字，店铺用商品里的 shop.id。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 TikTok？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条 TikTok 内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [官方 API 价格与限制：TikTok 官方 API 收费吗（2026）？Display、Research 与商业内容 API 门槛全解析](https://feedmcp.com/zh/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [对比：抖音数据采集 API 哪家好（2026）？官方开放平台、第三方 API、自建爬虫与 FeedMCP 对比](https://feedmcp.com/zh/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [对比：2026 海外六大社媒托管 MCP 对比：FeedMCP vs SocialAPI、SocialCrawl、SocialTap 与 Apify](https://feedmcp.com/zh/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [对比：2026 商用 TikTok 数据 API 对比：替代限学术的官方 Research API（视频搜索、热搜、评论、Shop 与欧洲广告库）](https://feedmcp.com/zh/compare/tiktok-commercial-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么让 Claude 或 Cursor 读取 TikTok 视频、字幕、评论、广告和 TikTok Shop？](https://feedmcp.com/zh/answers/can-claude-read-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么批量导出 TikTok 视频评论成 CSV，用来找跨境选品痛点？](https://feedmcp.com/zh/answers/export-tiktok-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/tiktok/](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
