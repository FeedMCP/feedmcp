---
title: "小红书 MCP 服务：25 个接口，让 Claude、Cursor 读小红书 | FeedMCP"
description: "小红书远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 25 个小红书接口，每次 $0.0086 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/xiaohongshu/"
---
[MCP](../mcp.md) / [小红书](../apis/xiaohongshu.md)


# 小红书 MCP 服务：让 Claude、Cursor 与 AI 直接读小红书数据

一行配置把 **小红书 MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **25 个小红书公开数据接口**。每次 **$0.0086 起**，按次付费，失败不收费，无需小红书账号或 Cookie。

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

## 2. 在 AI 里可以覆盖的 25 个小红书接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [小红书笔记详情](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.notes.get` | 一篇笔记的标题、正文、话题、封面、作者，以及点赞、收藏、评论、分享数 | $0.03（自动选择备用线路时 $0.07 / $0.10） |
| [小红书笔记评论](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.notes.comments.list` | 一篇笔记下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.03（自动选择备用线路时 $0.07 / $0.10） |
| [小红书博主资料](https://feedmcp.com/zh/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.users.get` | 博主的昵称、小红书号、简介、头像，以及粉丝、关注、获赞与收藏数 | $0.03 |
| [小红书博主的笔记](https://feedmcp.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.users.notes.list` | 一个博主发过的笔记，从新到旧，可翻页 | $0.03 |
| [小红书笔记搜索](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.notes.search` | 按关键词搜笔记，可按综合、最新、最多点赞排序，可限定发布时间 | $0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12） |
| [小红书评论的回复](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.notes.comments.replies.list` | 一条小红书评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.03 |
| [小红书账号搜索](https://feedmcp.com/zh/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.users.search` | 按关键词找小红书账号：用户 ID、小红书号、昵称、简介、头像、认证和粉丝数，每页 20 个 | $0.03 |
| [蒲公英博主搜索](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.pgy.creators.search` | 在蒲公英按笔记内容或昵称找博主：粉丝数、图文和视频报价、阅读和互动中位数、阅读成本、视频完播率、粉丝增长，每页 20 个 | $0.06 |
| [蒲公英博主资料](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.pgy.creators.get` | 一个博主在蒲公英上的资料：昵称、小红书号、地区、标签、粉丝数、获赞与收藏、商业笔记数、图文和视频报价、签约机构 | $0.06 |
| [蒲公英博主数据概览](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.pgy.creators.metrics` | 蒲公英给一个博主的核心数据：曝光、阅读和互动中位数，图文和视频的预估 CPM、CPE、阅读成本，30 天粉丝增长率和回复率 | $0.06 |
| [蒲公英博主笔记表现](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.pgy.creators.performance` | 一个博主近 30 天笔记的表现：曝光、阅读、互动、点赞、收藏、评论、分享的中位数，互动率、视频完播率、图文 3 秒阅读率，以及百赞和千赞比例 | $0.06 |
| [蒲公英博主每日数据](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.pgy.creators.costs.history` | 一个博主最近 30 天每天的曝光、阅读、互动，以及 CPM、CPE、CPV | $0.06 |
| [蒲公英博主粉丝画像](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.pgy.creators.followers.get` | 一个博主粉丝的分布：性别、年龄、省份、城市、设备和兴趣，每项带占比 | $0.06 |
| [蒲公英博主粉丝质量](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.pgy.creators.followers.metrics` | 一个博主近 30 天的涨粉、活跃粉丝、互动粉丝、阅读粉丝和购买粉丝的人数和占比 | $0.06 |
| [蒲公英博主粉丝趋势](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.pgy.creators.followers.history` | 一个博主最近 30 天每天的粉丝数 | $0.06 |
| [蒲公英博主笔记案例](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.pgy.creators.notes.list` | 一个博主的 8 篇笔记（最新、阅读最多或互动最多），带蒲公英给的曝光、阅读、互动和收藏数，以及合作品牌 | $0.06 |
| [蒲公英相似博主](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.pgy.creators.similar.list` | 蒲公英推荐的和这个博主相似的博主：粉丝数和图文、视频报价，每页 4 个 | $0.06 |
| [蒲公英笔记数据](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.pgy.notes.get` | 蒲公英给品牌看的一篇笔记的数据：标题、正文、曝光、阅读、点赞、收藏、评论、分享 | $0.06 |
| [蒲公英内容广场热门笔记](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.pgy.notes.trending` | 蒲公英内容广场的热门笔记榜：小红书热门、产品种草、电商推广、蒲公英合作等 8 个榜，近 3–30 天，带阅读、点赞、收藏、评论数 | $0.06 |
| [蒲公英关键词概览](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.pgy.keywords.metrics` | 一个关键词在小红书近 30 天的搜索指数、笔记数、创作者数、曝光、阅读、互动，以及和上个周期比的变化 | $0.06 |
| [蒲公英关键词每日指数](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.pgy.keywords.history` | 一个关键词最近约 3 个月每天的搜索指数、笔记数、创作者数、曝光、阅读和互动 | $0.06 |
| [蒲公英关键词关联词](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.pgy.keywords.related` | 用户搜这个词之前和之后还搜了什么：每个词的搜索指数，用来扩选题。冷门词可能没有关联词，这时返回空列表、不扣费 | $0.06 |
| [小红书商品搜索](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.shop.products.search` | 按关键词搜小红书商城的商品：标题、售价、原价、销量、是否有货、店铺和主图，每页约 20 个，可往后翻页 | $0.025 |
| [小红书商品详情](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.shop.products.get` | 一个小红书商品的标题、售价、原价、销量、各规格的价格和有没有货、商品参数、主图和详情图、优惠，以及店铺评分和总销量 | $0.025 |
| [小红书商品评价](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `xiaohongshu.shop.products.reviews.list` | 一个小红书商品的买家评价：内容、星级、日期、买的规格、图片、印象标签、点赞数和回复数，每页 20 条，可往后翻页 | $0.0086 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些小红书接口和对应价格」（免费，不扣费）
- 「调用 `xiaohongshu.notes.get` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.03」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装小红书 MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.0086 起，失败不收费。

### 使用小红书 MCP 需要我自己的小红书账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### 小红书 MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[小红书 完整 HTTP API 文档](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
