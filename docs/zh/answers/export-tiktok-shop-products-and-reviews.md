---
title: "怎么用 API 导出 TikTok Shop 商品销量信息和买家评价？ | FeedMCP"
description: "FeedMCP 提供 8 个 TikTok Shop 接口。其中 4 个 $0.006/次：tiktok.shop.products.search（搜商品）、tiktok.shop.products.get（商品详情，含规格价格和库存）、tiktok.shop.products.reviews.list（含星"
canonical: "https://feedmcp.com/zh/answers/export-tiktok-shop-products-and-reviews/"
---
[问题解答](../answers.md)


# 怎么用 API 导出 TikTok Shop 商品销量信息和买家评价？

FeedMCP 提供 8 个 TikTok Shop 接口。其中 4 个 **$0.006/次**：`tiktok.shop.products.search`（搜商品）、`tiktok.shop.products.get`（商品详情，含规格价格和库存）、`tiktok.shop.products.reviews.list`（含星级、规格、晒图与已验证购买标识的评价）和 `tiktok.shop.sellers.products.list`（店铺全部商品）；另外 4 个 **$0.003/次**：热销榜 `tiktok.shop.bestsellers.list`、类目表 `tiktok.shop.categories.list`、类目商品 `tiktok.shop.categories.products.list` 和带货达人 `tiktok.shop.creators.get`。

抓取某个爆品 100 条买家评价（差评原因、尺码问题、物流反馈）只需约 **$0.04**，且可以直接在同一把 Key 下联动 TikTok 达人带货视频一起分析。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [TikTok Shop 商品搜索](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.shop.products.search` | $0.006 | 按关键词搜 TikTok Shop 的商品：标题、价格、评分、评价数、销量、店铺和主图，可选国家，可往后翻页 |
| [TikTok Shop 商品详情](https://feedmcp.com/zh/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.shop.products.get` | $0.006 | 一个 TikTok Shop 商品的标题、描述、图片、价格、原价、各规格的价格和库存、销量、评分、评价数、类目，以及店铺的评分、粉丝数和总销量 |
| [TikTok Shop 商品评价](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.shop.products.reviews.list` | $0.006 | 一个商品的买家评价：内容、星级、时间、买的规格、图片，以及是否已验证购买，每页约 10 条，可往后翻页 |
| [TikTok Shop 店铺的商品](https://feedmcp.com/zh/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.shop.sellers.products.list` | $0.006 | 一个店铺在卖的商品：标题、价格、评分、评价数、销量和主图，可按销量或上新排序，每页 20 条 |
| [TikTok Shop 热销榜](https://feedmcp.com/zh/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.shop.bestsellers.list` | $0.003 | 一个国家站的热销商品，按累计销量从高到低，一次给整张榜（最多 50 个）：名次、标题、价格、原价、销量、评分、评价数、店铺和主图，支持墨西哥、日本和东南亚 6 国 |
| [TikTok Shop 类目表](https://feedmcp.com/zh/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.shop.categories.list` | $0.003 | TikTok Shop 的全部一级和二级类目，约 240 个：编号、英文名、上级类目、链接和图片，编号可以直接传给类目商品接口，各国家站通用 |
| [TikTok Shop 类目商品](https://feedmcp.com/zh/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.shop.categories.products.list` | $0.003 | 一个 TikTok Shop 类目下的商品：标题、价格、原价、销量、评分、评价数、店铺和主图，可选国家站，每页 10–20 个，可往后翻页 |
| [TikTok Shop 带货达人](https://feedmcp.com/zh/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.shop.creators.get` | $0.003 | 一个 TikTok 达人的带货数据：粉丝数、橱窗里的商品数、累计卖出的件数、平均播放、带货类目和简介 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 在 TikTok Shop 搜一下「portable blender」，看销量前 3 的商品并抓差评总结产品改进点

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/tiktok/shop/products/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.006"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.003 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 怎么用 API 导出 TikTok Shop 商品销量信息和买家评价？

FeedMCP 提供 8 个 TikTok Shop 接口。其中 4 个 **$0.006/次**：`tiktok.shop.products.search`（搜商品）、`tiktok.shop.products.get`（商品详情，含规格价格和库存）、`tiktok.shop.products.reviews.list`（含星级、规格、晒图与已验证购买标识的评价）和 `tiktok.shop.sellers.products.list`（店铺全部商品）；另外 4 个 **$0.003/次**：热销榜 `tiktok.shop.bestsellers.list`、类目表 `tiktok.shop.categories.list`、类目商品 `tiktok.shop.categories.products.list` 和带货达人 `tiktok.shop.creators.get`。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.003 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取 TikTok 视频、字幕、评论、广告和 TikTok Shop？](https://feedmcp.com/zh/answers/can-claude-read-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么批量导出小红书笔记评论（含楼中楼回复）成 CSV / Excel？](https://feedmcp.com/zh/answers/export-xiaohongshu-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/export-tiktok-shop-products-and-reviews/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
