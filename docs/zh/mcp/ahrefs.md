---
title: "Ahrefs MCP 服务：4 个接口，让 Claude、Cursor 查 DR 和外链 | FeedMCP"
description: "Ahrefs 远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 4 个 Ahrefs 接口，每次 $0.0086 起，不需要 Ahrefs 账号。"
canonical: "https://feedmcp.com/zh/mcp/ahrefs/"
---
[MCP](../mcp.md) / [Ahrefs](../apis/ahrefs.md)


# Ahrefs 数据 MCP 服务：让 Claude、Cursor 直接查 DR 和外链

一行配置把 **Ahrefs MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **4 个 Ahrefs 接口**。每次 **$0.0086 起**，按次付费，失败不收费，不需要 Ahrefs 账号。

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

## 2. 在 AI 里可以覆盖的 4 个 Ahrefs 接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [Ahrefs 网站概况](https://feedmcp.com/zh/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ahrefs.domains.get` | 一个网站的 Ahrefs 数据：域名评分 DR、每月自然流量、这些流量值多少广告费、外链数和有多少个网站链接过来 | $0.0116 |
| [Ahrefs 外链](https://feedmcp.com/zh/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ahrefs.domains.backlinks.list` | 链接到一个网站的前 20 条外链：来源网页和标题、指向哪个网页、链接文字，以及来源网站的 DR | $0.0233 |
| [Ahrefs 关键词难度](https://feedmcp.com/zh/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ahrefs.keywords.get` | 一个关键词在 Ahrefs 上的难度 KD（0–100）、月搜索量、每次点击的广告价，以及排到前 10 大约要多少个网站链接过来 | $0.0124 |
| [Ahrefs 关键词建议](https://feedmcp.com/zh/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ahrefs.keywords.related.list` | 从一个词出发，拿到 Ahrefs 给的最多 20 个相关词和 20 个问句，每个带搜索量区间和难度档 | $0.0086 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些 Ahrefs 接口和对应价格」（免费，不扣费）
- 「查一下这 10 个网站的 DR 和外链数，按 DR 从高到低排（给域名）」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装 Ahrefs MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.0086 起，失败不收费。

### 需要 Ahrefs 账号吗？

不需要。有 FeedMCP 的 API Key 就能查。

### Ahrefs MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[Ahrefs 完整 HTTP API 文档](https://feedmcp.com/zh/apis/ahrefs/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/ahrefs/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
