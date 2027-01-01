---
title: "TikTok MCP 服务：19 个接口，让 Claude、Cursor 读 TikTok | FeedMCP"
description: "TikTok 远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 19 个 TikTok 接口，每次 $0.003 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/tiktok/"
---
[MCP](../mcp.md) / [TikTok](../apis/tiktok.md)


# TikTok MCP 服务：让 Claude、Cursor 与 AI 直接读 TikTok 数据

一行配置把 **TikTok MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **19 个 TikTok 公开数据接口**。每次 **$0.003 起**，按次付费，失败不收费，无需 TikTok 账号或 Cookie。

## 1. 一行命令装进你的 AI

### Claude Code

```bash
claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp \
  --header "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Cursor (`~/.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "feedmcp": {
      "url": "https://api.feedmcp.com/mcp",
      "headers": {
        "Authorization": "Bearer fmk_live_你的Key"
      }
    }
  }
}
```

还没有 API Key？到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)用邮箱注册即送 **$0.10 免费试用额度**（不用绑卡），建议为 AI 单独建一把设好花费上限的 Key。更多客户端（WorkBuddy、DeepSeek、豆包工作、ChatGPT、Dify、n8n、OpenClaw）见 [15 个 AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

## 2. 在 AI 里可以覆盖的 19 个 TikTok 接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [TikTok 视频搜索](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.videos.search` | 按关键词搜视频，可按相关度或最多点赞排序，可限定发布时间和地区 | $0.003 |
| [TikTok 视频详情](https://feedmcp.com/zh/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.videos.get` | 一条视频的文案、话题、封面、时长、作者，以及播放、点赞、评论、分享、收藏数 | $0.003 |
| [TikTok 视频评论](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.videos.comments.list` | 一条视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 |
| [TikTok 账号资料](https://feedmcp.com/zh/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.users.get` | 账号的昵称、用户名、简介、头像、认证，以及粉丝、关注、作品和获赞数 | $0.003 |
| [TikTok 账号的视频](https://feedmcp.com/zh/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.users.videos.list` | 一个账号发过的视频，从新到旧，可翻页 | $0.003 |
| [TikTok 热门搜索](https://feedmcp.com/zh/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.trends.list` | TikTok 今天的热门搜索词 | $0.003 |
| [TikTok 广告搜索](https://feedmcp.com/zh/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.ads.search` | 按关键词或广告主名字搜 TikTok 公开广告库（在欧洲投放的广告）：广告主、文案、视频、首次和最近投放日期、触达人数区间，每页 12 条 | $0.006 |
| [TikTok 广告详情](https://feedmcp.com/zh/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.ads.get` | TikTok 广告库里的一条广告：广告主、视频、封面、投放的国家、首次和最近投放日期、触达人数区间 | $0.006 |
| [TikTok Shop 商品搜索](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.shop.products.search` | 按关键词搜 TikTok Shop 的商品：标题、价格、评分、评价数、销量、店铺和主图，可选国家，可往后翻页 | $0.006 |
| [TikTok Shop 商品详情](https://feedmcp.com/zh/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.shop.products.get` | 一个 TikTok Shop 商品的标题、描述、图片、价格、原价、各规格的价格和库存、销量、评分、评价数、类目，以及店铺的评分、粉丝数和总销量 | $0.006 |
| [TikTok Shop 商品评价](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.shop.products.reviews.list` | 一个商品的买家评价：内容、星级、时间、买的规格、图片，以及是否已验证购买，每页约 10 条，可往后翻页 | $0.006 |
| [TikTok Shop 店铺的商品](https://feedmcp.com/zh/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.shop.sellers.products.list` | 一个店铺在卖的商品：标题、价格、评分、评价数、销量和主图，可按销量或上新排序，每页 20 条 | $0.006 |
| [TikTok Shop 热销榜](https://feedmcp.com/zh/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.shop.bestsellers.list` | 一个国家站的热销商品，按累计销量从高到低，一次给整张榜（最多 50 个）：名次、标题、价格、原价、销量、评分、评价数、店铺和主图，支持墨西哥、日本和东南亚 6 国 | $0.003 |
| [TikTok Shop 类目商品](https://feedmcp.com/zh/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.shop.categories.products.list` | 一个 TikTok Shop 类目下的商品：标题、价格、原价、销量、评分、评价数、店铺和主图，可选国家站，每页 10–20 个，可往后翻页 | $0.003 |
| [TikTok Shop 类目表](https://feedmcp.com/zh/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.shop.categories.list` | TikTok Shop 的全部一级和二级类目，约 240 个：编号、英文名、上级类目、链接和图片，编号可以直接传给类目商品接口，各国家站通用 | $0.003 |
| [TikTok Shop 带货达人](https://feedmcp.com/zh/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.shop.creators.get` | 一个 TikTok 达人的带货数据：粉丝数、橱窗里的商品数、累计卖出的件数、平均播放、带货类目和简介 | $0.003 |
| [TikTok 评论的回复](https://feedmcp.com/zh/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.videos.comments.replies.list` | 一条 TikTok 评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 |
| [TikTok 账号搜索](https://feedmcp.com/zh/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.users.search` | 按关键词找 TikTok 账号：用户名、昵称、简介、头像、认证，以及粉丝、关注、作品和获赞数，每页 20 个 | $0.003 |
| [TikTok 视频字幕](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `tiktok.videos.transcript.get` | TikTok 视频说了什么：全文和带时间的分段；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） | $0.006 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些 TikTok 接口和对应价格」（免费，不扣费）
- 「调用 `tiktok.videos.search` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.003」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装 TikTok MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.003 起，失败不收费。

### 使用 TikTok MCP 需要我自己的 TikTok 账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### TikTok MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[TikTok 完整 HTTP API 文档](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
