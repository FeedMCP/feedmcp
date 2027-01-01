---
title: "抖音 MCP 服务：31 个接口，让 Claude、Cursor 读抖音 | FeedMCP"
description: "抖音远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 31 个抖音接口，每次 $0.003 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/douyin/"
---
[MCP](../mcp.md) / [抖音](../apis/douyin.md)


# 抖音 MCP 服务：让 Claude、Cursor 与 AI 直接读抖音数据

一行配置把 **抖音 MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **31 个抖音公开数据接口**。每次 **$0.003 起**，按次付费，失败不收费，无需抖音账号或 Cookie。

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

## 2. 在 AI 里可以覆盖的 31 个抖音接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [抖音作品详情](https://feedmcp.com/zh/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.videos.get` | 一个作品的文案、话题、封面、时长、作者，以及播放、点赞、评论、分享、收藏数 | $0.003 |
| [抖音作品评论](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.videos.comments.list` | 一个作品下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 |
| [抖音账号资料](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.users.get` | 账号的昵称、抖音号、简介、头像、认证，以及粉丝、关注、作品、获赞数 | $0.003 |
| [抖音账号的作品](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.users.videos.list` | 一个账号发过的作品，从新到旧，可翻页 | $0.003 |
| [抖音热榜](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.trends.list` | 抖音热榜此刻的热点词：排名、热度和标签 | $0.003 |
| [抖音视频搜索](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.videos.search` | 按关键词搜视频，可按综合、最多点赞、最新发布排序，可限定发布时间 | $0.03 |
| [抖音评论的回复](https://feedmcp.com/zh/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.videos.comments.replies.list` | 一条抖音评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 |
| [抖音账号搜索](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.users.search` | 按关键词找抖音账号：sec_user_id、昵称、头像，以及粉丝、获赞和作品数，每页 30 个 | $0.003 |
| [抖音账号换星图 ID](https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.xingtu.creators.lookup` | 用抖音账号的 sec_user_id（或主页链接）查它在星图上的达人 ID，星图类接口都要这个 ID | $0.003 |
| [星图达人搜索](https://feedmcp.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.xingtu.creators.search` | 在星图达人广场按昵称或内容找达人：粉丝数、报价、预期播放、互动率、完播率、CPM 和星图指数，每页 20 个，可按粉丝数筛选 | $0.006 |
| [星图达人资料](https://feedmcp.com/zh/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.xingtu.creators.get` | 一个星图达人的昵称、头像、性别、地区、粉丝数、内容标签，以及对应的抖音账号 | $0.006（自动选择备用线路时 $0.07） |
| [星图达人报价](https://feedmcp.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.xingtu.creators.rates.get` | 一个达人在星图上每种合作的报价：植入视频、定制视频、短剧、共创等，含原价和结算方式（人民币） | $0.06 |
| [星图达人粉丝画像](https://feedmcp.com/zh/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.xingtu.creators.followers.get` | 一个达人粉丝的分布：性别、年龄、省份、城市、城市等级、设备品牌、兴趣和八大人群，每项带人数和占比 | $0.006 |
| [星图达人观众画像](https://feedmcp.com/zh/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.xingtu.creators.audience.get` | 看过这个达人作品的观众分布：性别、年龄、地域、城市等级、设备、兴趣和八大人群 | $0.006 |
| [星图达人传播数据](https://feedmcp.com/zh/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.xingtu.creators.metrics` | 一个达人近期作品的播放中位数、平均点赞评论分享、互动率、完播率、平均观看时长，以及预估 CPM 和 CPE | $0.006（自动选择备用线路时 $0.15） |
| [星图达人性价比](https://feedmcp.com/zh/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.xingtu.creators.costs.get` | 星图对一个达人的预估播放量和预估 CPM、CPE（21-60 秒和 60 秒以上视频，人民币） | $0.01 |
| [星图达人内容分布](https://feedmcp.com/zh/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.xingtu.creators.content_mix.get` | 一个达人近期作品都是什么内容：每个内容类型的作品数和占比 | $0.006 |
| [星图达人的作品](https://feedmcp.com/zh/apis/douyin/xingtu/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.xingtu.creators.videos.list` | 一个达人的作品，带星图给的播放量、点赞、评论、完播率和互动率，每页 20 条 | $0.006 |
| [星图相似达人](https://feedmcp.com/zh/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.xingtu.creators.similar.list` | 星图推荐的和这个达人内容相近的达人：粉丝数、预期播放、星图指数和 CPM | $0.003 |
| [星图视频数据报告](https://feedmcp.com/zh/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.xingtu.videos.report.get` | 星图对一条抖音视频的数据：播放量、点赞、评论、分享、收藏、完播率、互动率和时长 | $0.006 |
| [巨量算数关键词指数](https://feedmcp.com/zh/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.index.keywords.history` | 1–5 个关键词在抖音每天的综合指数和搜索指数，默认最近 30 天，可限定省份。只有巨量算数收录的词才有数据，搜索量很小的长尾词查不到 | $0.01 |
| [巨量算数关联词](https://feedmcp.com/zh/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.index.keywords.related` | 和一个关键词关联最强的词（按周算）：关联度排名、搜索指数和关联度变化。只有巨量算数收录的词才有数据，搜索量很小的长尾词查不到 | $0.003 |
| [巨量算数关键词人群画像](https://feedmcp.com/zh/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.index.keywords.audience.get` | 在抖音搜和看这个关键词的人：年龄、性别、省份、城市、城市等级和兴趣分布，每项带占比和 TGI | $0.003 |
| [巨量算数实时热点](https://feedmcp.com/zh/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.index.trends.list` | 巨量算数的实时热点榜或上升最快的热点榜，约 30 条：热点、热度指数和分类 | $0.003 |
| [巨量算数高指数视频](https://feedmcp.com/zh/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.index.videos.search` | 巨量算数为一个关键词推荐的高指数视频：文案、作者、点赞、指数、时长，可只看低粉爆款、高完播、高涨粉或高点赞的 | $0.003 |
| [巨量算数达人核心指标](https://feedmcp.com/zh/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.index.creators.metrics` | 一个达人近 7 天和近 30 天平均每天的点赞、涨粉、分享和评论，以及环比变化 | $0.003 |
| [巨量算数达人粉丝画像](https://feedmcp.com/zh/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.index.creators.audience.get` | 一个达人粉丝的性别、年龄、省份、城市、城市等级、设备品牌、设备价格和兴趣，每项带占比和 TGI | $0.003 |
| [巨量算数达人热门视频](https://feedmcp.com/zh/apis/douyin/index/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.index.creators.videos.list` | 一个达人在一段时间（最多 30 天）里的热门视频，可按点赞、评论、分享、涨粉、指数或发布时间排，每类 12 条 | $0.003 |
| [抖音账号每日数据](https://feedmcp.com/zh/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.users.history` | 一个抖音账号最近一段时间每天新增的点赞、作品、评论或分享数 | $0.003 |
| [抖音商品详情](https://feedmcp.com/zh/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.shop.products.get` | 一个抖音商城商品的标题、售价、原价、销量、规格选项、商品参数、主图和详情图、运费、服务保障和店铺 | $0.025 |
| [抖音商品搜索](https://feedmcp.com/zh/apis/douyin/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `douyin.shop.products.search` | 按关键词搜抖音商城商品：标题、价格、主图、店铺和搜索名次，平台给出时还有近 30 天销量、好评率和类目。只有第一页，约 10–30 个 | $0.0124 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些抖音接口和对应价格」（免费，不扣费）
- 「调用 `douyin.videos.get` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.003」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装抖音 MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.003 起，失败不收费。

### 使用抖音 MCP 需要我自己的抖音账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### 抖音 MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[抖音 完整 HTTP API 文档](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
