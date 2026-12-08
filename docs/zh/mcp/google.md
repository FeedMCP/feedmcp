---
title: "Google 广告透明中心 MCP 服务：3 个接口，让 Claude、Cursor 读 Google 广告透明中心 | FeedMCP"
description: "Google 广告透明中心远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 3 个 Google 广告透明中心接口，每次 $0.004 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/google/"
---
[MCP](../mcp.md) / [Google 广告透明中心](../apis/google.md)


# Google 广告透明中心 MCP 服务：让 Claude、Cursor 与 AI 直接读 Google 广告透明中心数据

一行配置把 **Google 广告透明中心 MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **3 个 Google 广告透明中心公开数据接口**。每次 **$0.004 起**，按次付费，失败不收费，无需 Google 广告透明中心账号或 Cookie。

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

还没有 API Key？到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)用邮箱注册即送 **$0.10 免费试用额度**（不用绑卡），建议为 AI 单独建一把设好花费上限的 Key。更多客户端（WorkBuddy、DeepSeek、豆包工作、ChatGPT、Dify、n8n、OpenClaw）见 [12 个 AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

## 2. 在 AI 里可以覆盖的 3 个 Google 广告透明中心接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [Google 广告主的广告](https://feedmcp.com/zh/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google.advertisers.ads.list` | Google 广告透明中心里一个广告主的广告：格式（文字、图片、视频）、首次和最近投放时间、预览图，每页 40 条；可按国家和格式筛选 | $0.004 |
| [Google 广告详情](https://feedmcp.com/zh/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google.ads.get` | Google 广告透明中心里的一条广告：标题、描述、图片、格式、投放的国家，以及首次和最近投放时间 | $0.004 |
| [Google 广告主搜索](https://feedmcp.com/zh/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google.advertisers.search` | 按名字找 Google 广告透明中心里的广告主：广告主 ID、名字、所在国家和大约有多少条广告，每次最多 10 个 | $0.004 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些 Google 广告透明中心接口和对应价格」（免费，不扣费）
- 「调用 `google.advertisers.ads.list` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.004」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装 Google 广告透明中心 MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.004 起，失败不收费。

### 使用 Google 广告透明中心 MCP 需要我自己的 Google 广告透明中心账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### Google 广告透明中心 MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[Google 广告透明中心 完整 HTTP API 文档](https://feedmcp.com/zh/apis/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
