---
title: "抖音数据采集 API 哪家好（2026）？官方开放平台、第三方 API、自建爬虫与 FeedMCP 对比 | FeedMCP"
description: "抖音视频、评论、账号、搜索和星图达人数据怎么拿：对比抖音开放平台、TikHub、JustOneAPI、数据 SaaS、自建爬虫和 FeedMCP 的接口范围、计费方式、失败计费和 MCP 接入，附 FeedMCP 线上实测耗时和常见任务的花费。"
canonical: "https://feedmcp.com/zh/compare/douyin-and-tiktok-data-api/"
---
[方案对比](../compare.md)


# 抖音数据采集 API 哪家好（2026）？官方开放平台、第三方 API、自建爬虫与 FeedMCP 对比

**先说结论**：要抖音的视频、评论、账号、搜索和达人数据，最省事的是第三方按次计费 API。抖音开放平台的接口大多以用户授权为前提，读的是授权账号自己的数据，视频搜索要单独申请权限；自建爬虫要一直跟 `a_bogus` 签名、滑块验证和代理池较劲。第三方里，**TikHub** 有约 330 个抖音接口（同一个动作常有 Web、App 等几个版本），按次计费；**JustOneAPI** 文档列出 61 个抖音接口，侧重星图、直播和抖音电商，价格要登录后台才能看；**FeedMCP** 精选 30 个常用接口（含星图 12 个、巨量算数 8 个），调用失败不收费，每次调用可设价格上限，分析一位达人（资料、最近 30 条作品和每条的第一页评论）约 $0.099，盯 10 个关键词一个月约 $9.00；同一把 Key、同一套字段还能查 TikTok、小红书、YouTube 等 33 个平台，AI 用一个 MCP 地址就能调用。

## 按需求选（一分钟版）

- 只要视频、评论、账号、搜索这些基础数据：三家第三方都够用，区别在计费细节。FeedMCP 调用失败不扣费、每次调用都能设价格上限，做一件事花多少钱事先就能算清。
- 要用星图的达人报价、粉丝画像、性价比来筛达人：FeedMCP 有 12 个常用星图接口（达人搜索、资料、报价、粉丝和观众画像、传播数据、性价比、相似达人等），抖音账号可以直接换成星图 ID 查报价。
- 要同时看抖音和 TikTok、小红书、YouTube、Instagram：选 FeedMCP，33 个平台都返回同一套帖子、评论、账号字段，不用每个平台各写一套解析。
- 只分析自家企业号的数据：走抖音开放平台，官方渠道、数据最权威。
- 在 Claude、Cursor、WorkBuddy 里让 AI 直接查：三家第三方都有远程 MCP。TikHub 每个平台一个地址，光抖音就有 329 个工具；JustOneAPI 和 FeedMCP 都是一个地址，FeedMCP 只有 4 个工具，AI 先查目录再调用，占的上下文少。

## 核心维度对比

| 方案 | 抖音数据范围 | 计费方式 | 失败与花费控制 | 免费试用 | AI / MCP 接入 |
| --- | --- | --- | --- | --- | --- |
| **FeedMCP** | 30 个接口：基础 10 个（视频、评论和回复、账号、搜索、热榜、账号每日数据）、星图 12 个、巨量算数 8 个 | 按次计费，每个接口标价公开；分析一位达人（33 次调用）约 $0.099 | 失败不收费；每次调用可设价格上限，每把 Key 可设总额度 | 注册送 $0.10，不用绑卡 | 一个地址覆盖 33 个平台，4 个工具；支持 OAuth 授权 |
| **TikHub** | 约 330 个接口，分 Web、App V3、搜索、热点榜、星图、巨量算数、DOU+ 等系列，同一个动作常有几个版本 | 按次计费（单价见其价格页） | 价格页未写明失败是否收费；文档未列出单次限价 | 注册送 $0.05（约 50 次），部分接口不能用 | 每个平台一个地址，抖音 329 个工具；用 API Key 连接 |
| **JustOneAPI** | 文档列出 61 个，含基础数据、星图、直播、抖音电商和抖音指数 | 价格登录后台查看 | 官网与文档未写明失败是否收费 | 注册后可在线免费试用 | 一个地址，支持 OAuth 和 API Token |
| 抖音开放平台（官方） | 以用户授权为主：授权账号的资料、粉丝画像和作品数据；视频搜索、图文搜索要单独申请权限；没有读取任意作品评论或星图报价的接口 | 要注册开发者、创建应用并通过审核 | — | — | 无 |
| 数据 SaaS（蝉妈妈、飞瓜等） | 网页看板、榜单和达人库为主；原始数据接口通常要买会员或谈企业合作 | 会员或企业年费 | — | 视产品而定 | 视产品而定 |
| 自建爬虫 | 网页上能看到的理论上都能抓 | 代理、账号和人力成本 | 失败和封号成本自己承担 | — | 自己封装 |

## 做一件事要花多少钱

只看单价算不清总账，按要做的事算更直观。下表按[抖音接口目录](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)的当前标价自动计算，调用失败不计费。

| 要做的事 | 调用哪些接口 | 调用次数 | FeedMCP 花费 |
| --- | --- | --- | --- |
| 分析一位达人 | 账号资料 1 次 + 作品列表 2 页（最近 30 条）+ 每条作品的第一页评论 30 次 | 33 | **$0.099** |
| 分析一位达人，并查星图报价 | 上面这些 + 抖音账号换星图 ID 1 次 + 星图报价 1 次 | 35 | **$0.162** |
| 读一条爆款视频的 200 条评论 | 评论接口每页 20 条，翻 10 页 | 10 | **$0.03** |
| 比较 30 位候选达人的星图报价 | 每位达人换星图 ID 1 次 + 星图报价 1 次 | 60 | **$1.89** |
| 盯 10 个关键词一个月 | 每个关键词每天搜一页最新视频，10 × 30 天 | 300 | **$9.00** |

注册送的 $0.10 不用绑卡，够把第一行完整做一遍，或者调 33 次评论接口、3 次视频搜索。每次调用可以设价格上限，超过就不调用、不扣费；每把 Key 还能设总额度，脚本或 AI 反复调用也不会花超预算。下面这个请求搜一周内点赞最多的露营视频，并把这次调用的上限设为 $0.03：

```bash
curl -G "https://api.feedmcp.com/v1/douyin/videos/search" \
  --data-urlencode "keyword=露营" -d sort=likes -d time=week \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.03"
```

## FeedMCP 抖音接口的实测表现

下表是 FeedMCP 线上 2026-11-21 至 2026-12-09 真实调用的耗时，只算带了有效 Key、参数正确的请求。耗时从 FeedMCP 收到请求算到返回结果，包含上游取数的时间。

| 接口 | 中位耗时 | 90% 的请求在 |
| --- | --- | --- |
| [抖音视频搜索](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare) | 2.8 秒 | 3.3 秒内 |
| [抖音作品评论](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare) | 1.5 秒 | 2.4 秒内 |
| [抖音账号资料](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare) | 4.9 秒 | 6.4 秒内 |
| [抖音账号的作品](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare) | 2.9 秒 | 8.4 秒内 |
| [抖音作品详情](https://feedmcp.com/zh/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare) | 1.4 秒 | 2.5 秒内 |
| [抖音账号搜索](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare) | 2.1 秒 | 2.5 秒内 |

调用失败不收费；当前价格以[抖音接口目录](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)为准。

## 合规边界：哪些能取，哪些别碰

- **只取公开内容**：公开作品、公开评论、公开账号资料、榜单和指数。私密作品、仅好友可见的内容和私信，任何渠道都不该拿。FeedMCP 不需要、也不接收你的抖音账号或 Cookie。
- **个人信息要克制**：评论者的昵称、头像属于个人信息。做舆情分析时按需取、只做汇总统计，不要拼成个人档案，也不要拿去做营销骚扰。处理个人信息要符合《个人信息保护法》。
- **别整站搬运**：把抓到的视频和文案大批量重新发布，或者用来做和抖音直接竞争的产品，容易引发不正当竞争和著作权纠纷。
- **商用前请法务看一眼**：本页不构成法律意见，具体边界取决于用途、数据量和所在地区的法规。FeedMCP 的使用规则见[可接受使用政策](https://feedmcp.com/zh/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)。

## TikTok 数据怎么拿

TikTok 官方的 Research API 只对通过审核的学术研究者开放，Commercial Content API 只覆盖广告等商业内容，做产品或业务分析基本用不上。FeedMCP 有 15 个 TikTok 接口：视频、评论和回复、账号、搜索、热门搜索，另有 TikTok 广告库、TikTok Shop 商品和评价、视频字幕（$0.006/次）。它们和抖音接口用同一把 Key、返回同一套字段，出海团队可以一边看抖音，一边看 TikTok。

## 资料来源

- TikHub：官网价格页（tikhub.io/zh/pricing）、OpenAPI 文档（api.tikhub.io/openapi.json）和 MCP 平台列表（mcp.tikhub.io/platforms）。
- JustOneAPI：官网首页（justoneapi.com/zh/）和接口文档（docs.justoneapi.com/llms.txt）。
- 抖音开放平台：开发者文档的 OpenAPI 列表和「抖音视频搜索」接口说明（developer.open-douyin.com）。

以上核对日期 2026-12-09。价格和接口会变，请以各家官网为准；如有出入，欢迎写信告诉我们更正。

## 什么时候适合用 FeedMCP

- 出海品牌、跨境卖家要同时看国内抖音的爆款趋势和海外 TikTok、TikTok Shop 的反馈，或者再加上小红书、YouTube，一套字段全部搞定
- 让 Claude、Cursor、WorkBuddy 等 AI 直接查抖音：一个 MCP 地址、4 个工具，支持 OAuth 授权，不用把 Key 贴进客户端
- 要严格控制花费：调用失败不收费，每次调用可设价格上限，每把 Key 可设总额度

## 什么时候更适合其他方案

- 只分析自家企业号，或者做需要用户授权的应用 → 抖音开放平台
- 运营同学只想在网页上看榜单、查达人，不写代码 → 蝉妈妈、飞瓜这类数据 SaaS

## 进一步了解

- [抖音 30 个接口和价格](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [TikTok 15 个接口](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [用 Python 调用抖音 API](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [FeedMCP 和 TikHub 怎么选](https://feedmcp.com/zh/compare/feedmcp-vs-tikhub/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [FeedMCP 和 JustOneAPI 怎么选](https://feedmcp.com/zh/compare/feedmcp-vs-justoneapi/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)

## 常见问题

### 抖音官方有开放 API 吗？能按关键词搜别人的视频吗？

有抖音开放平台，但接口大多以用户授权为前提，读的是授权账号自己的资料、粉丝和作品数据。官方也有「抖音视频搜索」接口（scope `aweme.dy.video_search`），需要单独申请「抖音视频垂搜（对外）」权限，能否开通由平台审核。读取任意作品的评论、星图达人报价，官方 OpenAPI 列表里没有（核对日期 2026-12-09）。

### 抖音数据 API 一般多少钱？

第三方大多按次计费，按要做的事估算更直观。在 FeedMCP 上分析一位达人最近 30 条作品和每条的第一页评论约 $0.099，再查星图报价约 $0.162，盯 10 个关键词一个月约 $9.00；调用失败不收费，每个接口的标价都公开在接口目录里。TikHub 的单价见其价格页，JustOneAPI 的价格登录后台才能看。

### 调用失败会扣钱吗？

FeedMCP 调用失败不收费，上游出错或超时的请求都不扣费。截至 2026-12-09，TikHub 和 JustOneAPI 的公开页面没有写明失败请求是否收费。

### 用 API 拿抖音数据合法吗？

取公开内容做分析通常没有问题，但要避开私密内容，克制地处理评论者昵称等个人信息，不要整站搬运或做直接竞争的产品。商用前请让法务确认，本页不构成法律意见。

### 能在 Claude、Cursor、WorkBuddy 里直接用吗？

可以。把 `https://api.feedmcp.com/mcp` 加成远程 MCP 服务器，用 OAuth 授权或填 API Key，就能直接说「搜一下这周点赞最多的露营视频，总结评论里大家在吐槽什么」。AI 会先用免费的 `find` 和 `describe` 找接口、看价格，再调用。

### 可以先免费对比体验 FeedMCP 的数据质量吗？

可以。在[控制台](https://feedmcp.com/zh/console/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)用邮箱注册即送 $0.10 免费额度（不用绑卡），足够调 33 次 $0.003 接口或 3 次 $0.03 接口；目录、价格和状态查询永久免费。

## 更多对比

- [2026 社媒数据 API 与 MCP 哪家好：FeedMCP、DataXAPI、Qovia、AIsa 与原始接口方案对比](https://feedmcp.com/zh/compare/best-social-media-data-apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [原始社媒 API 与 FeedMCP 怎么选？统一返回格式、MCP 与费用控制](https://feedmcp.com/zh/compare/raw-social-apis-vs-feedmcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [社媒数据 MCP 服务器对比（2026）：FeedMCP、TikHub、JustOneAPI、浏览器 MCP 与开源爬虫 MCP 怎么选](https://feedmcp.com/zh/compare/social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [小红书数据接口怎么选？官方开放平台、MediaCrawler、SaaS 工具与 FeedMCP 对比](https://feedmcp.com/zh/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [微信公众号数据接口对比：官方 MP API、wewe-rss、新榜与 FeedMCP 怎么选？](https://feedmcp.com/zh/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [X（Twitter）官方 API 价格对比（2026）：官方按资源计费与 FeedMCP 按次计费](https://feedmcp.com/zh/compare/x-twitter-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [社媒数据接入选 MCP 还是 REST API？什么时候用哪一种](https://feedmcp.com/zh/compare/mcp-vs-rest-api-for-social-data/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [FeedMCP 和 TikHub 怎么选？多平台社交媒体数据 API 对比：价格、平台、MCP 与跨平台搜索](https://feedmcp.com/zh/compare/feedmcp-vs-tikhub/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [FeedMCP 和 JustOneAPI 怎么选？社交媒体与电商数据 API 对比：平台、价格、跨平台搜索](https://feedmcp.com/zh/compare/feedmcp-vs-justoneapi/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [2026 海外六大社媒托管 MCP 对比：FeedMCP vs SocialAPI、SocialCrawl、SocialTap 与 Apify](https://feedmcp.com/zh/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [2026 第三方 YouTube 数据 API 对比：突破每日 10,000 配额限制、提取公开字幕与楼中楼评论](https://feedmcp.com/zh/compare/youtube-data-api-alternatives/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [2026 免授权公开 Instagram 数据 API 对比：Reels 关键词搜索、Hashtag、主页与二级评论](https://feedmcp.com/zh/compare/instagram-public-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [2026 商用 TikTok 数据 API 对比：替代限学术的官方 Research API（视频搜索、热搜、评论、Shop 与欧洲广告库）](https://feedmcp.com/zh/compare/tiktok-commercial-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)

---

网页版: https://feedmcp.com/zh/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare

---

> 在线文档：[https://feedmcp.com/zh/compare/douyin-and-tiktok-data-api/](https://feedmcp.com/zh/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
