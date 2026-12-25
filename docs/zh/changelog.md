---
title: "更新日志 | FeedMCP"
description: "查看 FeedMCP 当前定价、新增接口、功能更新和调用规则。"
canonical: "https://feedmcp.com/zh/changelog/"
---
# 更新日志

## 当前定价（第 11 版）

按次接口每次 $0.003 起，按条接口每条 $0.0005 起。部分接口可能自动使用更高的备用档位。[查看完整价目表与备用价格](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

## 2026-12-24 · 新增必须先登录的 MCP 地址

有些客户端连上 `https://api.feedmcp.com/mcp` 后不会提示登录。现在可以改用 `https://api.feedmcp.com/mcp/login`：一连接就要求在浏览器里登录 FeedMCP，工具和价格不变，API Key 也能用。原来的地址照常可用。

## 2026-12-15 · 自动备用线路与调用限价

部分接口支持自动切换备用线路，试用账户可能优先使用稳定线路。通过 HTTP 的 `X-Max-Price` 或 MCP 的 `max_price` 可设置单次最高费用。跨平台搜索只对成功返回的平台计费。

## 2026-12-11 · 小红书笔记详情加备用线路

小红书笔记详情（`xiaohongshu.notes.get`）支持备用线路。使用加价备用档位时，返回的 `meta.billing.route` 为 `backup`。

## 2026-11-21 · MCP 支持 OAuth 登录

在 ChatGPT、Claude 里添加 FeedMCP 连接器时，只填 `https://api.feedmcp.com/mcp`，在浏览器里登录 FeedMCP 点「允许」即可，不用再复制 API Key。按 MCP 授权规范实现：OAuth 2.1 授权码 + PKCE（S256）、动态注册客户端、刷新令牌轮换。授权记录显示在控制台的 API Key 页，随时可以吊销。**需要注意**：`/mcp` 现在要求登录或 Key，没带凭证时返回 401（之前可以匿名调用 find 和 describe）；用 API Key 的接法不变。

## 2026-11-20 · 新增视频字幕

新增 7 个接口：YouTube、TikTok、Instagram、X、LinkedIn、Reddit 的视频字幕和 Meta 广告的视频字幕。新增「字幕」统一对象，有全文、带时间的分段和来源（平台字幕还是 AI 转写）。AI 转写只做 2 分钟以内的视频，更长的返回新错误码 `video_too_long`，不收费；没有字幕时返回「对象不存在」，也不收费。现在一共 21 个平台、193 个接口。

## 2026-11-20 · X 接口支持按条结算

X 的引用、提及、对话串和账号搜索支持按返回条数结算。`meta.billing` 记录计费单位 `unit`、条数 `items` 和单价 `price_per_item`。可在 `prices.json` 中通过 `unit` 为 `item` 识别这些接口。

## 2026-11-20 · 新增 X 的引用、提及、对话串、长文和账号搜索

新增 5 个接口：帖子的引用、账号被提及、整个对话串、X 长文全文和账号搜索。现在一共 21 个平台、186 个接口。

## 2026-11-20 · 新增 X 的粉丝、转发者、社区和列表

新增 9 个接口：账号的粉丝和关注、帖子的转发者、社区资料、社区成员、社区帖子、列表帖子、列表成员和列表关注者。现在一共 21 个平台、181 个接口。

## 2026-11-20 · 新增微信搜一搜、微信指数和公众号主体

新增 8 个接口：公众号文章搜索、视频号视频搜索、微信账号搜索（公众号、服务号、视频号、小程序）、微信指数、搜一搜联想词、公众号主体信息、视频号评论的回复和视频号直播回放。新增「微信搜一搜」平台。现在一共 21 个平台、172 个接口。

## 2026-11-20 · 新增巨量算数指数

新增 9 个接口：关键词每日指数、关联词、关键词人群画像、实时热点、高指数视频、达人核心指标、达人粉丝画像、达人热门视频，以及抖音账号每日数据。分布对象多了 TGI；抖音账号和星图达人多了数字 uid。现在一共 20 个平台、164 个接口。

## 2026-11-20 · 新增小红书蒲公英达人数据

新增 15 个接口：蒲公英博主搜索、资料、数据概览、笔记表现、每日数据、粉丝画像、粉丝质量、粉丝趋势、笔记案例、相似博主、笔记数据、内容广场热门笔记，以及关键词概览、每日指数和关联词。现在一共 20 个平台、155 个接口。

## 2026-11-20 · 新增抖音星图达人数据

新增 12 个接口：抖音账号换星图 ID、达人搜索、达人资料、报价、粉丝画像、观众画像、传播数据、性价比、内容分布、作品、相似达人和视频数据报告。新增达人、报价、分布、数据指标四种统一对象。现在一共 20 个平台、140 个接口。

## 2026-11-20 · 新增评论的回复和账号搜索

新增 19 个接口。评论的回复（楼中楼）：TikTok、抖音、小红书、快手、知乎、微博、Instagram、B 站、YouTube、公众号；账号搜索：TikTok、抖音、小红书、快手、知乎、微博、Instagram、YouTube 频道、B 站。搜到的账号 ID 可以直接传给账号资料和作品接口。YouTube 评论多了 `replies_token` 字段，用来取回复。现在一共 20 个平台、128 个接口。

## 2026-11-20 · 新增 TikTok 广告库和 TikTok Shop

新增 6 个接口：TikTok 广告库（欧洲投放的广告）的搜索和广告详情；TikTok Shop 的商品搜索、商品详情、商品评价和店铺商品。新增「商品」统一对象；评价用评论对象，多了星级、规格、晒图和是否已验证购买。现在一共 20 个平台、109 个接口。

## 2026-11-20 · 新增广告库：Meta、Google、LinkedIn

新增 9 个接口：Meta 广告库的广告搜索、广告主的广告、广告详情和广告主搜索；Google 广告透明中心的广告主的广告、广告详情和广告主搜索；LinkedIn 广告库的搜索和广告详情。新增「广告」这种统一对象，三个广告库用同一种字段。现在一共 20 个平台、103 个接口。

## 2026-11-20 · 新增 Reddit、LinkedIn、Facebook、Pinterest

新增 18 个接口：Reddit 搜索、版块帖子、帖子、评论和版块资料；LinkedIn 帖子搜索、帖子、个人资料、公司主页和公司帖子；Facebook 公开主页、主页帖子、帖子和评论；Pinterest 搜索、Pin 详情和画板；Threads 账号的帖子。现在一共 18 个平台、94 个接口。

## 2026-11-20 · 新增 Threads、Telegram、快手、视频号、知乎

新增 25 个接口：Threads 帖子、回复、账号和搜索；Telegram 公开频道、频道消息和单条消息；快手作品、评论、账号、搜索和热榜；视频号账号、作品和评论；知乎问题、回答、评论、用户、搜索和热榜。现在一共 14 个平台、76 个接口。

## 2026-11-20 · 新增 TikTok、YouTube、Instagram、X

新增 23 个接口：TikTok 视频、评论、账号、搜索和热搜；YouTube 视频、评论、频道和搜索；Instagram 账号、帖子、评论、话题和 Reels 搜索；X 帖子、回复、账号、搜索和趋势。和原有平台用同一种返回格式。热榜接口拿到空列表时不再收费，按平台出错处理，可以直接重试。

## 2026-11-19 · 首批 28 个接口

覆盖小红书、抖音、微信公众号、微博、B 站 5 个平台：内容、评论、账号、搜索和热榜。全部接口用同一种返回格式和错误格式；失败不收费；支持 Idempotency-Key、X-Max-Price 和 Key 花费上限。MCP 服务提供 find、describe、call、account 四个工具。

---

网页版: https://feedmcp.com/zh/changelog/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site

---

> 在线文档：[https://feedmcp.com/zh/changelog/](https://feedmcp.com/zh/changelog/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
