---
title: "SEO 关键词和外链 MCP 服务：10 个接口，让 Claude、Cursor 查排名词和外链 | FeedMCP"
description: "SEO 关键词和外链远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 10 个 SEO 关键词和外链接口，每次 $0.0465 起，不需要 SEO 工具的账号。"
canonical: "https://feedmcp.com/zh/mcp/seo/"
---
[MCP](../mcp.md) / [SEO 关键词和外链](../apis/seo.md)


# SEO 数据 MCP 服务：让 Claude、Cursor 直接查排名词和外链

一行配置把 **SEO 关键词和外链 MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **10 个 SEO 关键词和外链接口**。每次 **$0.0465 起**，按次付费，失败不收费，不需要 SEO 工具的账号。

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

## 2. 在 AI 里可以覆盖的 10 个 SEO 关键词和外链接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [网站排名的关键词](https://feedmcp.com/zh/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `seo.domains.keywords.list` | 一个网站在 Google 上有排名的关键词，带来流量最多的在前：排第几、排名的网页、大约带来多少流量、搜索量、难度、每次点击的广告价和搜索意图，可选国家，每页 100 个，可往后翻页 | $0.1008 |
| [网站流量最多的网页](https://feedmcp.com/zh/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `seo.domains.pages.list` | 一个网站里哪些网页从 Google 拿到流量：排名词最多的 100 个网页，每个带每月大约的流量、值多少广告费、有多少个词排在前 3 和前 10，以及排名新增、上升、下降的词数，可选国家 | $0.0698 |
| [网站的搜索竞争对手](https://feedmcp.com/zh/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `seo.domains.competitors.list` | 和一个网站在 Google 上抢同一批关键词的网站，最多 50 个：共同的关键词数、平均排名、一共有多少个排名词、每月大约的流量和值多少广告费，可选国家 | $0.0465 |
| [和竞品的关键词差距](https://feedmcp.com/zh/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `seo.domains.keyword_gap.list` | 拿你的网站和一个竞品比：竞品有排名而你没有的词，或者两边都有排名的词，最多 100 个，给竞品带来流量最多的在前，每个带搜索量、难度、每次点击的广告价、搜索意图和两边各排第几 | $0.0543 |
| [外链明细](https://feedmcp.com/zh/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `seo.domains.backlinks.list` | 谁链接到一个网站或一个网页：最多 100 个来源网站，每个列一条链接，带来源网页、链接文字、是不是 dofollow、第一次和最近一次发现的时间、来源网站有多强和垃圾分 | $0.0775 |
| [链接过来的网站](https://feedmcp.com/zh/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `seo.domains.referring_domains.list` | 有哪些网站链接到一个网站：最强的 100 个，每个带链接数、有多少个网页链接过来、多少是 nofollow、垃圾分和第一次发现的时间 | $0.062 |
| [外链锚文本](https://feedmcp.com/zh/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `seo.domains.anchors.list` | 别人链接到一个网站时用的是什么文字：最多 100 种，每种带链接数、有多少个网站在用、多少是 nofollow、垃圾分和第一次发现的时间 | $0.062 |
| [关键词搜索量和难度（批量）](https://feedmcp.com/zh/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `seo.keywords.metrics.list` | 一次查最多 100 个关键词：月搜索量、难度（0–100）、每次点击的广告价、广告竞争度、出价区间、搜索意图和最近 12 个月每月的搜索量，可选国家。查一个词和查 100 个词一个价 | $0.0698 |
| [长尾关键词](https://feedmcp.com/zh/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `seo.keywords.suggestions.list` | 从一个词出发，拿到最多 100 个包含它的搜索词，搜得最多的在前，每个带月搜索量、难度、每次点击的广告价、搜索意图和最近 12 个月的搜索量，可选国家 | $0.0698 |
| [AI 提问量](https://feedmcp.com/zh/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `seo.keywords.ai_volume.list` | 美国用户每月大约有多少次向 AI 助手问到这些关键词，一次最多 100 个，带最近 12 个月每月的数字，用来挑 GEO 要做的词。数字是估算 | $0.0558 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些 SEO 关键词和外链接口和对应价格」（免费，不扣费）
- 「这个竞品在美国靠哪些关键词拿流量？列出前 100 个，标出难度低于 30 的（给域名）」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装 SEO 关键词和外链 MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.0465 起，失败不收费。

### 需要买 SEO 工具的套餐吗？

不需要。按次付费，有 FeedMCP 的 API Key 就能查。

### SEO 关键词和外链 MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[SEO 关键词和外链 完整 HTTP API 文档](https://feedmcp.com/zh/apis/seo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/seo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
