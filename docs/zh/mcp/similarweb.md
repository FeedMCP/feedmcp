---
title: "Similarweb MCP 服务：3 个接口，让 Claude、Cursor 查网站流量 | FeedMCP"
description: "Similarweb 远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 3 个 Similarweb 接口，每次 $0.003 起，不需要 Similarweb 账号。"
canonical: "https://feedmcp.com/zh/mcp/similarweb/"
---
[MCP](../mcp.md) / [Similarweb](../apis/similarweb.md)


# Similarweb MCP 服务：让 Claude、Cursor 直接查网站流量

一行配置把 **Similarweb MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **3 个 Similarweb 接口**。每次 **$0.003 起**，按次付费，失败不收费，不需要 Similarweb 账号。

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

## 2. 在 AI 里可以覆盖的 3 个 Similarweb 接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [Similarweb 网站流量](https://feedmcp.com/zh/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `similarweb.sites.get` | 一个网站的流量估算：月访问量、跳出率、每次看几页、平均停留多久、全球和国家排名、前 5 个国家占比、前三大流量来源、社交来源、带来流量的搜索词、同类网站和公司信息 | $0.006 |
| [Similarweb 同类网站](https://feedmcp.com/zh/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `similarweb.sites.similar.list` | 和一个网站最像的网站，最多 20 个：域名、相似度、月访问量、类目、在主要国家的排名和网站介绍，用来找竞品 | $0.003 |
| [Similarweb 网站受众](https://feedmcp.com/zh/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `similarweb.sites.audience.get` | 一个网站的访问者是谁：男女比例、年龄分布、还常看哪些类目、话题和网站，以及自然搜索和付费搜索各占多少 | $0.006 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些 Similarweb 接口和对应价格」（免费，不扣费）
- 「查一下 nike.com、adidas.com 和 puma.com 的月访问量、跳出率和前 5 个国家，列成表」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装 Similarweb MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.003 起，失败不收费。

### 需要 Similarweb 账号吗？

不需要。有 FeedMCP 的 API Key 就能查。

### Similarweb MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[Similarweb 完整 HTTP API 文档](https://feedmcp.com/zh/apis/similarweb/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/similarweb/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
