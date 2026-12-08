---
title: "LinkedIn MCP 服务：8 个接口，让 Claude、Cursor 读 LinkedIn | FeedMCP"
description: "LinkedIn 远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 8 个 LinkedIn 接口，每次 $0.004 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/linkedin/"
---
[MCP](../mcp.md) / [LinkedIn](../apis/linkedin.md)


# LinkedIn MCP 服务：让 Claude、Cursor 与 AI 直接读 LinkedIn 数据

一行配置把 **LinkedIn MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **8 个 LinkedIn 公开数据接口**。每次 **$0.004 起**，按次付费，失败不收费，无需 LinkedIn 账号或 Cookie。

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

## 2. 在 AI 里可以覆盖的 8 个 LinkedIn 接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [LinkedIn 帖子搜索](https://feedmcp.com/zh/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `linkedin.posts.search` | 按关键词找公开帖子，带作者、时间、点赞和评论数；结果来自搜索引擎收录的 LinkedIn 页面 | $0.004 |
| [LinkedIn 帖子详情](https://feedmcp.com/zh/apis/linkedin/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `linkedin.posts.get` | 一条公开帖子的正文、作者、时间、点赞和评论数；视频帖带字幕 | $0.004 |
| [LinkedIn 个人资料](https://feedmcp.com/zh/apis/linkedin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `linkedin.users.get` | 一个人的公开资料：名字、头像、地区、简介、关注人数，以及工作经历和教育 | $0.004 |
| [LinkedIn 公司主页](https://feedmcp.com/zh/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `linkedin.companies.get` | 公司的介绍、行业、规模、总部、官网、关注人数和员工数 | $0.004 |
| [LinkedIn 公司发的帖子](https://feedmcp.com/zh/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `linkedin.companies.posts.list` | 公司主页最近发的帖子：正文、时间和链接，每页 10 条，可往后翻页 | $0.004 |
| [LinkedIn 广告搜索](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `linkedin.ads.search` | 按关键词或公司搜 LinkedIn 广告库：广告主、文案、标题、图片视频、广告类型和出资方，每页 24 条；可按国家筛选 | $0.004 |
| [LinkedIn 广告详情](https://feedmcp.com/zh/apis/linkedin/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `linkedin.ads.get` | LinkedIn 广告库里的一条广告：广告主、文案、标题、图片视频、落地页、广告类型、出资方，以及有的话投放日期和展示量 | $0.004 |
| [LinkedIn 视频字幕](https://feedmcp.com/zh/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `linkedin.posts.transcript.get` | LinkedIn 帖子里的视频说了什么，全文；只在 LinkedIn 自己给视频生成了字幕时才有 | $0.006 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些 LinkedIn 接口和对应价格」（免费，不扣费）
- 「调用 `linkedin.posts.search` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.004」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装 LinkedIn MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.004 起，失败不收费。

### 使用 LinkedIn MCP 需要我自己的 LinkedIn 账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### LinkedIn MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[LinkedIn 完整 HTTP API 文档](https://feedmcp.com/zh/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
