---
title: "社媒数据 MCP 服务（OAuth 免 Key）：让 ChatGPT、Claude、Cursor 读小红书、抖音、公众号 | FeedMCP"
description: "一个远程 MCP 地址（https://api.feedmcp.com/mcp）让 ChatGPT、Claude、Cursor、WorkBuddy 直接读取微博、知乎、B 站、小红书、抖音、公众号、TikTok 等 45 个平台公开数据。支持 OAuth 2.1 一键登录（不用填 API Key），低至 $0.003/次起（64% 接口 ≤ $0.006/次，小红书/公众号按上游成本 $0.03–$0.04/次），注册送 $0.10 试用，失败不收费。"
canonical: "https://feedmcp.com/zh/mcp/"
---
# 社媒数据 MCP 服务（OAuth 免 Key）：让 ChatGPT、Claude、Cursor 读小红书、抖音、公众号

[![FeedMCP MCP connector](https://glama.ai/mcp/connectors/com.feedmcp/mcp/badges/score.svg)](https://glama.ai/mcp/connectors/com.feedmcp/mcp)

一个远程 MCP 地址（https://api.feedmcp.com/mcp）让 ChatGPT、Claude、Cursor、WorkBuddy 直接读取微博、知乎、B 站、小红书、抖音、公众号、TikTok 等 45 个平台公开数据。支持 OAuth 2.1 一键登录（不用填 API Key），低至 $0.003/次起（64% 接口 ≤ $0.006/次，小红书/公众号按上游成本 $0.03–$0.04/次），注册送 $0.10 试用，失败不收费。

在 **ChatGPT、Claude（网页版 / 桌面版）或豆包工作**中只填一个地址 `https://api.feedmcp.com/mcp` 用 **OAuth 登录点「允许」（不用填 API Key）**，或在 Cursor、Claude Code、Codex、Cherry Studio、WorkBuddy 中接入同一地址，直接说你要什么数据，AI 就能自动找到接口、查看价格并调用。共 311 个接口，按次付费低至 **$0.0005/条、$0.003/次起**（64% 接口 ≤ $0.006/次，微博/知乎/B 站/TikTok/YouTube 搜索与抖音评论均 $0.003/次；小红书/抖音主搜索/公众号按上游风控成本透明计价 $0.03–$0.04/次），失败不收费。

| 项目 | 值 |
| --- | --- |
| 地址 | `https://api.feedmcp.com/mcp` |
| 传输方式 | Streamable HTTP |
| 认证 | OAuth 2.1 一键登录（PKCE S256 + 动态注册，不用填 Key），或 `Authorization: Bearer fmk_live_…` |
| OAuth 发现元数据 | `https://api.feedmcp.com/.well-known/oauth-protected-resource/mcp` · `https://api.feedmcp.com/.well-known/oauth-authorization-server` |
| 工具 | `find` · `describe` · `call` · `account` |
| 参考单价 | 低至 $0.0005/条、**$0.003/次起**（64% 接口 ≤ $0.006/次；小红书/抖音主搜索/公众号 $0.03–$0.04/次），失败 $0.00，详见[定价](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |

专门看 ChatGPT / Claude 免 Key 读小红书和抖音步骤：[不用填 API Key：用 OAuth 让 ChatGPT、Claude 读小红书和抖音（2026）](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)。

## 第一步：选一种登录方式

- **OAuth（不用 Key）**：ChatGPT、Claude 的连接器和其他支持 OAuth 的客户端，只填地址，连接时在浏览器里登录 FeedMCP 并点「允许」。新邮箱自动注册，送 $0.10 试用额度，不用绑卡。
- **API Key**：Claude Code、Cursor、Codex、Cherry Studio 和脚本可以用 Key。到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)用邮箱注册，建议给 AI 单独建一把 Key，并设一个花费上限。

## 第二步：装进你的 AI

以下是常用客户端的极简配置；如果你在用 **ChatGPT、DeepSeek、WorkBuddy、豆包工作、通义千问、Windsurf、Dify 或 n8n**，请直接看 [15 个客户端详细接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)。

### ChatGPT、Claude（网页版 / 桌面版）连接器

添加自定义连接器，地址填 `https://api.feedmcp.com/mcp`，认证选 OAuth（不用填 Key）。点连接后浏览器会打开 FeedMCP 登录页：用邮箱验证码登录，看清授权的应用后点「允许」即可。授权记录在[控制台的 API Key 页](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)，可以随时吊销。

### Claude Code

```bash
claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer fmk_live_你的Key"
```

### Cursor

在 `~/.cursor/mcp.json` 里加上：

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

### Codex

在 `~/.codex/config.toml` 里加上：

```toml
[mcp_servers.feedmcp]
url = "https://api.feedmcp.com/mcp"
http_headers = { Authorization = "Bearer fmk_live_你的Key" }
```

### Cherry Studio

设置 → MCP 服务器 → 添加：类型选「可流式传输的 HTTP」，地址填 `https://api.feedmcp.com/mcp`，请求头加 `Authorization: Bearer fmk_live_…`。

### 其他支持 MCP 的客户端

地址 `https://api.feedmcp.com/mcp`，传输方式 Streamable HTTP。支持 OAuth 的客户端直接登录授权，连上后没有提示登录就把地址换成 `https://api.feedmcp.com/mcp/login`；否则加请求头 `Authorization: Bearer fmk_live_…`。

## 第三步：直接说你要什么

- 「这条 TikTok 视频下面大家在问什么」（贴上链接）
- 「YouTube 上这个月讲露营装备的视频，按播放量排个序」
- 「看看这篇小红书笔记下面大家在问什么」（贴上链接）
- 「抖音现在热榜前 10 是什么，挑三个适合做美妆选题的」
- 「把这个公众号最近 20 篇文章的标题和链接列出来」

## 四个工具

| 工具 | 做什么 | 扣费 |
| --- | --- | --- |
| `find` | 按你说的话找合适的接口，返回 ID 和价格 | 免费 |
| `describe` | 看一个接口的参数、返回字段和价格 | 免费 |
| `call` | 调用接口取数据，成功才扣费 | 按接口标价 |
| `account` | 查余额和这把 Key（或这次 OAuth 授权）已经花了多少 | 免费 |

完整说明见 [MCP 参考](https://feedmcp.com/zh/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)。

## 按平台查看 MCP 接入与接口（45 个平台）

| 平台 MCP 专页 | 接口数 | 起步价 |
| --- | --- | --- |
| [TikTok MCP](https://feedmcp.com/zh/mcp/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 19 | $0.003 |
| [YouTube MCP](https://feedmcp.com/zh/mcp/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 8 | $0.003 |
| [Instagram MCP](https://feedmcp.com/zh/mcp/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 9 | $0.003 |
| [X（Twitter） MCP](https://feedmcp.com/zh/mcp/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 21 | $0.0005 |
| [Threads MCP](https://feedmcp.com/zh/mcp/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 5 | $0.006 |
| [Telegram MCP](https://feedmcp.com/zh/mcp/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | $0.003 |
| [Reddit MCP](https://feedmcp.com/zh/mcp/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 6 | $0.006 |
| [LinkedIn MCP](https://feedmcp.com/zh/mcp/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 8 | $0.006 |
| [Facebook MCP](https://feedmcp.com/zh/mcp/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 7 | $0.003 |
| [Pinterest MCP](https://feedmcp.com/zh/mcp/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | $0.006 |
| [Meta 广告库 MCP](https://feedmcp.com/zh/mcp/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 5 | $0.006 |
| [Google 广告透明中心 MCP](https://feedmcp.com/zh/mcp/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | $0.006 |
| [小红书 MCP](https://feedmcp.com/zh/mcp/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 25 | $0.0086 |
| [抖音 MCP](https://feedmcp.com/zh/mcp/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 31 | $0.003 |
| [快手 MCP](https://feedmcp.com/zh/mcp/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 9 | $0.003 |
| [微信公众号 MCP](https://feedmcp.com/zh/mcp/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 8 | $0.03 |
| [视频号 MCP](https://feedmcp.com/zh/mcp/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 7 | $0.025 |
| [微信搜一搜 MCP](https://feedmcp.com/zh/mcp/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | $0.03 |
| [微博 MCP](https://feedmcp.com/zh/mcp/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 8 | $0.003 |
| [知乎 MCP](https://feedmcp.com/zh/mcp/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 10 | $0.003 |
| [B 站 MCP](https://feedmcp.com/zh/mcp/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 8 | $0.003 |
| [京东 MCP](https://feedmcp.com/zh/mcp/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 6 | $0.0038 |
| [淘宝 MCP](https://feedmcp.com/zh/mcp/taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 2 | $0.007 |
| [1688 MCP](https://feedmcp.com/zh/mcp/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 9 | $0.006 |
| [拼多多 MCP](https://feedmcp.com/zh/mcp/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | $0.0093 |
| [闲鱼 MCP](https://feedmcp.com/zh/mcp/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 4 | $0.003 |
| [得物 MCP](https://feedmcp.com/zh/mcp/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | $0.003 |
| [亚马逊 MCP](https://feedmcp.com/zh/mcp/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 9 | $0.003 |
| [eBay MCP](https://feedmcp.com/zh/mcp/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | $0.003 |
| [Etsy MCP](https://feedmcp.com/zh/mcp/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | $0.003 |
| [Temu MCP](https://feedmcp.com/zh/mcp/temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 2 | $0.006 |
| [Shopee MCP](https://feedmcp.com/zh/mcp/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | $0.003 |
| [速卖通 MCP](https://feedmcp.com/zh/mcp/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | $0.006 |
| [沃尔玛 MCP](https://feedmcp.com/zh/mcp/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 4 | $0.003 |
| [阿里国际站 MCP](https://feedmcp.com/zh/mcp/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 2 | $0.003 |
| [Google 购物 MCP](https://feedmcp.com/zh/mcp/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 4 | $0.003 |
| [Shopify MCP](https://feedmcp.com/zh/mcp/shopify/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 1 | $0.003 |
| [Google 搜索 MCP](https://feedmcp.com/zh/mcp/google_search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | $0.003 |
| [Google 趋势 MCP](https://feedmcp.com/zh/mcp/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 6 | $0.003 |
| [Similarweb MCP](https://feedmcp.com/zh/mcp/similarweb/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | $0.003 |
| [Ahrefs MCP](https://feedmcp.com/zh/mcp/ahrefs/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 4 | $0.0086 |
| [Semrush MCP](https://feedmcp.com/zh/mcp/semrush/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 2 | $0.0124 |
| [SEO 关键词和外链 MCP](https://feedmcp.com/zh/mcp/seo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 10 | $0.0465 |
| [网页检测 MCP](https://feedmcp.com/zh/mcp/web/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 2 | $0.003 |
| [AI 回答（GEO） MCP](https://feedmcp.com/zh/mcp/ai_answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 14 | $0.003 |

## 常见问题

### 不填 Key 能用吗？

能。支持 OAuth 的客户端（ChatGPT、Claude 的连接器等）连接时会打开浏览器让你登录 FeedMCP 并授权，不用复制 Key。两种方式都从同一个余额按次扣费，find 和 describe 不扣费。

### AI 会不会乱花钱？

给这个 AI 单独建一把 Key 并设花费上限，花到上限就停。AI 每次调用前也可以先用 describe 看价格，用 max_price 限定单次上限。

### 支持 ChatGPT 吗？

支持。在 ChatGPT 里添加连接器，地址填 `https://api.feedmcp.com/mcp`，认证选 OAuth，登录 FeedMCP 后点「允许」。

---

网页版: https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site
