---
title: "Google 搜索 MCP 服务：3 个接口，让 Claude、Cursor 查 Google 排名 | FeedMCP"
description: "Google 搜索远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 3 个 Google 搜索接口，每次 $0.003 起，不需要 Google 账号。"
canonical: "https://feedmcp.com/zh/mcp/google_search/"
---
[MCP](../mcp.md) / [Google 搜索](../apis/google_search.md)


# Google 搜索 MCP 服务：让 Claude、Cursor 直接查排名

一行配置把 **Google 搜索 MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **3 个 Google 搜索接口**。每次 **$0.003 起**，按次付费，失败不收费，不需要 Google 账号。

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

## 2. 在 AI 里可以覆盖的 3 个 Google 搜索接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [Google 搜索结果](https://feedmcp.com/zh/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google_search.results.search` | 一个关键词在 Google 上的自然搜索结果：排第几、标题、网址、摘要、网站名和日期，可选国家、语言、手机或电脑、最近多久，一次取 10 到 30 个，可往后翻到第 100 名，用来查排名、盯竞品 | $0.003 |
| [Google 相关问题和相关搜索](https://feedmcp.com/zh/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google_search.keywords.related.list` | 搜一个词时，Google 结果页上的「大家还问」问题和底部的相关搜索，可选国家、语言和设备，用来写常见问题、找选题和长尾词 | $0.003 |
| [Google 关键词搜索量（批量）](https://feedmcp.com/zh/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google_search.keywords.volume.list` | 一次查最多 1,000 个关键词在美国 Google 上的月搜索量，以及最近 12 个月每月的搜索量。一次一个价，词越多越划算；100 个以内用 seo.keywords.metrics.list 更便宜，还有难度和出价 | $0.2511 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些 Google 搜索接口和对应价格」（免费，不扣费）
- 「查一下 running shoes 在美国 Google 上的前 30 名，列出网站和标题」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装 Google 搜索 MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.003 起，失败不收费。

### 需要 Google 账号吗？

不需要。有 FeedMCP 的 API Key 就能查。

### Google 搜索 MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[Google 搜索 完整 HTTP API 文档](https://feedmcp.com/zh/apis/google_search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/google_search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
