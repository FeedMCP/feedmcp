---
title: "Google 趋势 MCP 服务：6 个接口，让 Claude、Cursor 查热搜和关键词 | FeedMCP"
description: "Google 趋势远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 6 个 Google 趋势接口，每次 $0.003 起，不需要 Google 账号。"
canonical: "https://feedmcp.com/zh/mcp/google_trends/"
---
[MCP](../mcp.md) / [Google 趋势](../apis/google_trends.md)


# Google 趋势 MCP 服务：让 Claude、Cursor 直接查热搜和关键词

一行配置把 **Google 趋势 MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **6 个 Google 趋势接口**。每次 **$0.003 起**，按次付费，失败不收费，不需要 Google 账号。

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

## 2. 在 AI 里可以覆盖的 6 个 Google 趋势接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [Google 趋势走势](https://feedmcp.com/zh/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google_trends.keywords.history.get` | 一个词的搜索热度怎么变：0–100 的走势，最近一小时到 2004 年至今都能看，可选国家，用来看淡旺季、判断一个词是在涨还是在跌 | $0.0062 |
| [Google 趋势对比](https://feedmcp.com/zh/apis/google_trends/keywords/compare/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google_trends.keywords.compare.list` | 2 到 5 个词放在同一把尺子上比搜索热度：每个词一条走势，最高的那一刻是 100，最近一小时到 2004 年至今都能看，可选国家 | $0.0062 |
| [Google 搜索联想词](https://feedmcp.com/zh/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google_trends.suggestions.list` | 在 Google 搜索框里输入一个词时，下拉框里联想出来的词，最多 10 个，可选网页、图片、新闻、YouTube 和购物，以及国家和语言，用来找长尾关键词 | $0.003 |
| [Google 热搜榜](https://feedmcp.com/zh/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google_trends.trending.list` | 一个国家或地区现在在 Google 上突然热起来的 10 个搜索词：大概搜索量、什么时候开始热、相关新闻的标题和链接，支持 52 个国家和地区 | $0.003 |
| [Google 趋势分地区热度](https://feedmcp.com/zh/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google_trends.keywords.regions.list` | 一个词在哪些国家搜得最多，选了国家就看各个州或省；一次最多 5 个词，可以比较每个地方更常搜哪一个。时间从最近一天到五年 | $0.003 |
| [Google 趋势相关词](https://feedmcp.com/zh/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google_trends.keywords.related.list` | 搜一个词的人还搜什么：最常搜的最多 25 个，带相对热度；涨得最快的最多 25 个，带涨幅。可选国家、时间和搜索类型，用来找新词和选题 | $0.003 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些 Google 趋势接口和对应价格」（免费，不扣费）
- 「「air fryer」最近五年的热度怎么变，每年哪几个月最高？」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装 Google 趋势 MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.003 起，失败不收费。

### 需要 Google 账号吗？

不需要。有 FeedMCP 的 API Key 就能查。

### Google 趋势 MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[Google 趋势 完整 HTTP API 文档](https://feedmcp.com/zh/apis/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
