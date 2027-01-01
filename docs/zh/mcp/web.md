---
title: "网页检测 MCP 服务：2 个接口，让 Claude、Cursor 查网页的 SEO 和速度 | FeedMCP"
description: "网页检测远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 2 个网页检测接口，每次 $0.003 起，不需要验证网站归属。"
canonical: "https://feedmcp.com/zh/mcp/web/"
---
[MCP](../mcp.md) / [网页检测](../apis/web.md)


# 网页检测 MCP 服务：让 Claude、Cursor 直接查网页的 SEO 和速度

一行配置把 **网页检测 MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **2 个网页检测接口**。每次 **$0.003 起**，按次付费，失败不收费，不需要验证网站归属。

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

## 2. 在 AI 里可以覆盖的 2 个网页检测接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [网页 SEO 体检](https://feedmcp.com/zh/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `web.pages.audit.get` | 检查一个网页的 SEO：能不能被收录、标题和描述、标准网址、h1、图片替代文字、内外链数量、结构化数据、分享卡片、多语言标记，以及 robots.txt 有没有拦住 Google 和 ChatGPT、Claude、Perplexity 的爬虫，并按轻重列出问题 | $0.003 |
| [网页测速](https://feedmcp.com/zh/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `web.pages.speed.get` | 用 Google Lighthouse 现场测一个网页：性能、无障碍、最佳做法和 SEO 四项得分，LCP、CLS、TBT 等加载用时，网页多大，以及没通过的检查项。可选手机或电脑，一般一分钟多 | $0.0155 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些网页检测接口和对应价格」（免费，不扣费）
- 「检查一下这个网页的 SEO，把要改的按轻重列出来（贴上网址）」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装网页检测 MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.003 起，失败不收费。

### 需要证明网站是我的吗？

不需要。只读公开网页，竞品的网页也能查。

### 网页检测 MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[网页检测 完整 HTTP API 文档](https://feedmcp.com/zh/apis/web/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/web/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
