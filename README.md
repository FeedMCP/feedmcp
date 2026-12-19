# FeedMCP — 小红书、抖音、微博、公众号、B站、X、YouTube 公开帖子搜索与评论 REST API & MCP | Social Media Data REST API, MCP Server & SDKs

[![FeedMCP MCP connector](https://glama.ai/mcp/connectors/com.feedmcp/mcp/badges/score.svg)](https://glama.ai/mcp/connectors/com.feedmcp/mcp)

> **中文简介**：一把 API Key、一套统一返回格式，提供**小红书（含蒲公英）、抖音（含星图与巨量算数）、微博、微信公众号/视频号/搜一搜、B站（哔哩哔哩）、知乎、快手**及 **X（Twitter）、YouTube、TikTok、Instagram、Reddit、Telegram、LinkedIn、四大广告库**等 21 个平台（193 个公开接口）的**公开帖子关键词搜索、定期评论采集、跨平台舆情监控 REST API 与远程 MCP 服务**（支持 ChatGPT / Claude OAuth 2.1 免 Key 授权登录，以及 Cursor、Codex、DeepSeek Harness、WorkBuddy 及任意 Python/JS/HTTP 后端）。按次付费 **$0.0003 起，失败不收费，注册送 $0.10**。👉 **[中文说明](./README.zh-CN.md)** · **[Apifox 中文在线调试文档](https://feedmcp.apifox.cn)** · **[193 接口单页速查](./docs/reference.md)** · **[21 平台实时状态页](https://feedmcp.com/zh/status/?utm_source=github)** · **[免费领 Key](https://feedmcp.com/zh/console/keys/?utm_source=github)**

[中文文档](./README.zh-CN.md) · [Apifox 中文文档](https://feedmcp.apifox.cn) · [API Reference (193)](./docs/reference.md) · [Website](https://feedmcp.com/?utm_source=github) · [Endpoints & Pricing](https://feedmcp.com/pricing/?utm_source=github) · [Live Status](https://feedmcp.com/status/?utm_source=github) · [Docs](https://feedmcp.com/docs/?utm_source=github) · [Integrations](https://feedmcp.com/integrations/?utm_source=github) · [Glama](https://glama.ai/mcp/connectors/com.feedmcp/mcp) · [`llms.txt`](https://feedmcp.com/llms.txt)

**Official Docs in 14 Languages**: [English](https://feedmcp.com/?utm_source=github) · [简体中文](https://feedmcp.com/zh/?utm_source=github) · [繁體中文](https://feedmcp.com/zh-hant/?utm_source=github) · [日本語](https://feedmcp.com/ja/?utm_source=github) · [한국어](https://feedmcp.com/ko/?utm_source=github) · [Español](https://feedmcp.com/es/?utm_source=github) · [Português](https://feedmcp.com/pt/?utm_source=github) · [Français](https://feedmcp.com/fr/?utm_source=github) · [Deutsch](https://feedmcp.com/de/?utm_source=github) · [Русский](https://feedmcp.com/ru/?utm_source=github) · [Bahasa Indonesia](https://feedmcp.com/id/?utm_source=github) · [Tiếng Việt](https://feedmcp.com/vi/?utm_source=github) · [Türkçe](https://feedmcp.com/tr/?utm_source=github) · [Italiano](https://feedmcp.com/it/?utm_source=github)

**One API key and one unified JSON schema for public post search, comment collection, social listening, creator analytics, ad libraries, and e-commerce data across 21 global and Chinese platforms (193 REST API & MCP endpoints)—including Xiaohongshu (RedNote), Douyin, Weibo, WeChat, Bilibili, X (Twitter), YouTube, TikTok, Instagram, and Reddit.** Pay per call starting at **$0.0003**; failed, timed-out, and missing-object calls are **always free**.

> **Note:** FeedMCP (`feedmcp.com`) is a hosted **social media data MCP server and HTTP API**. It is unrelated to open-source `feed-mcp` projects that parse RSS/Atom feeds.

---

## Why FeedMCP

- **21 platforms, 193 endpoints, one schema**: Posts, comments, accounts, trends, transcripts, ads, and products return the same field names across global and Chinese platforms.
- **Global + China coverage behind one key**: TikTok (+ Ads Library & TikTok Shop), YouTube, Instagram, X (Twitter), Threads, Telegram, Reddit, LinkedIn (+ Ads), Facebook, Pinterest, Meta Ad Library, Google Ads Transparency — alongside Xiaohongshu (RedNote + PGY), Douyin (+ Xingtu & Ocean Engine), Kuaishou, WeChat Official Accounts, WeChat Channels, WeChat Search & Index, Weibo, Zhihu, and Bilibili.
- **Pay per call, no subscription**: Starts at **$0.0003** (core Douyin/Weibo/Zhihu/Bilibili/TikTok/YouTube/X/Telegram endpoints from **$0.002/call**; Xiaohongshu details/comments & WeChat at **$0.02/call**, Xiaohongshu search with multi-upstream fallback at **$0.04/call**). Balances never expire. Sign up at [feedmcp.com/console](https://feedmcp.com/console/keys/?utm_source=github) for **$0.10 free trial credit** (no card required).
- **Agent-safe guardrails built in**: Per-key spend caps, per-request `X-Max-Price` / `max_price`, 24-hour `Idempotency-Key` replay, and explicit `charged` / `retry` fields on every error.
- **Public data only**: No platform logins, cookies, burner accounts, personal contact details, or video downloads.

---

## Quick Start: Remote MCP (`https://api.feedmcp.com/mcp`)

FeedMCP runs a stateless **Streamable HTTP** MCP server with 4 tools:
- `find` — discover endpoints and live prices in plain words (**free, no key**)
- `describe` — inspect parameters, fields, and pricing (**free, no key**)
- `call` — execute any endpoint with optional `max_price` and `idempotency_key`
- `account` — check remaining balance and key spend against its cap

### ChatGPT & Claude (Web / Desktop) — OAuth 2.1, No API Key Required
Add `https://api.feedmcp.com/mcp` as a custom MCP connector with **OAuth** authentication (RFC 9728 / RFC 8414 discovery + PKCE S256 dynamic registration). Sign in with your email code and click **Allow**—no manual API key copying needed. Guide: [ChatGPT & Claude OAuth MCP setup](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github).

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
        "Authorization": "Bearer fmk_live_YOUR_KEY"
      }
    }
  }
}
```

### OpenAI Codex CLI (`~/.codex/config.toml`)
```toml
[mcp_servers.feedmcp]
url = "https://api.feedmcp.com/mcp"
http_headers = { Authorization = "Bearer fmk_live_YOUR_KEY" }
```

### DeepSeek Harness (DSH) Plugin (`packages/dsh`)
```bash
dsh plugin --profile desktop add @feedmcp/dsh
```
See [`packages/dsh/README.en.md`](./packages/dsh/README.en.md) for setup and `FEEDMCP_API_KEY` configuration.

More client guides (Claude Desktop, Windsurf, Cherry Studio, ChatGPT Actions, DeepSeek, WorkBuddy, Doubao/Coze, Qwen, Dify & n8n): [docs/mcp-setup.md](./docs/mcp-setup.md) or [feedmcp.com/integrations/](https://feedmcp.com/integrations/?utm_source=github).

---

## Python SDK & CLI (`packages/python`)

Zero external runtime dependencies (Python 3.9+ stdlib only).

```bash
pip install feedmcp-sdk
```

```python
from feedmcp import FeedMCPClient

client = FeedMCPClient()  # reads FEEDMCP_API_KEY from env (optional for find/describe/prices/status)

# Free discovery (no key required)
matches = client.find("tiktok comments")

# Paid data call with budget cap
res = client.call(
    "tiktok.videos.comments.list",
    {"id": "7700200904678559006"},
    max_price="0.002",
)
print(len(res["data"]["items"]), res["meta"]["billing"])
```

CLI:
```bash
feedmcp find "xiaohongshu comments"
feedmcp describe douyin.trends.list
feedmcp status
feedmcp call douyin.trends.list --max-price 0.002
```

---

## JavaScript / TypeScript SDK & CLI (`packages/js`)

Zero external runtime dependencies (Node.js 18+ native `fetch`, full TypeScript definitions included).

```bash
npm install feedmcp
# or run CLI directly:
npx feedmcp find "youtube transcript"
```

```js
import { FeedMCPClient } from "feedmcp";

const client = new FeedMCPClient(); // reads process.env.FEEDMCP_API_KEY

const hits = await client.find("meta ads");
const res = await client.call("douyin.trends.list", {}, { maxPrice: "0.002" });
console.log(res.data.items.slice(0, 5));
```

---

## Supported Platforms (21 Platforms · 193 Endpoints)

| Platform | Endpoints | Starting Price | Highlights |
| --- | ---: | ---: | --- |
| [TikTok](https://feedmcp.com/apis/tiktok/?utm_source=github) | 15 | $0.002 | Videos, comments & replies, transcripts, profiles, trends, Ads Library, TikTok Shop products & reviews |
| [YouTube](https://feedmcp.com/apis/youtube/?utm_source=github) | 8 | $0.002 | Video search, details, timed transcripts, comments & replies, channels |
| [Instagram](https://feedmcp.com/apis/instagram/?utm_source=github) | 9 | $0.002 | Profiles, posts, Reels search, hashtags, comments & replies, transcripts |
| [X (Twitter)](https://feedmcp.com/apis/x/?utm_source=github) | 21 | $0.0003/item | Search, posts, replies, full threads, X Articles, quotes, mentions, communities, lists, trends, transcripts |
| [Threads](https://feedmcp.com/apis/threads/?utm_source=github) | 5 | $0.002 | Post search, posts, replies, profiles, user posts |
| [Telegram](https://feedmcp.com/apis/telegram/?utm_source=github) | 3 | $0.002 | Public channels, channel message history, single posts |
| [Reddit](https://feedmcp.com/apis/reddit/?utm_source=github) | 6 | $0.002 | Search, subreddit feeds, posts, comment trees, subreddit info, transcripts |
| [LinkedIn](https://feedmcp.com/apis/linkedin/?utm_source=github) | 8 | $0.002 | Post search, profiles, company pages & posts, LinkedIn Ad Library, transcripts |
| [Facebook](https://feedmcp.com/apis/facebook/?utm_source=github) | 4 | $0.002 | Public pages, page posts, posts, comments |
| [Pinterest](https://feedmcp.com/apis/pinterest/?utm_source=github) | 3 | $0.002 | Pin search, pins, boards |
| [Meta Ad Library](https://feedmcp.com/apis/meta/?utm_source=github) | 5 | $0.002 | Ad search, advertiser ads, ad details, video ad transcripts |
| [Google Ads Transparency](https://feedmcp.com/apis/google/?utm_source=github) | 3 | $0.002 | Advertiser search, advertiser ads, ad details |
| [Xiaohongshu (RedNote)](https://feedmcp.com/apis/xiaohongshu/?utm_source=github) | 22 | $0.02 | Notes, search, comments & replies, users + 15 PGY creator & keyword analytics endpoints |
| [Douyin](https://feedmcp.com/apis/douyin/?utm_source=github) | 29 | $0.002 | Videos, comments, trends, search + 12 Xingtu creator endpoints + 8 Ocean Engine index endpoints |
| [Kuaishou](https://feedmcp.com/apis/kuaishou/?utm_source=github) | 8 | $0.002 | Videos, comments & replies, users, search, trending |
| [WeChat Official Accounts](https://feedmcp.com/apis/wechat_mp/?utm_source=github) | 8 | $0.02 | Article full text, reads/likes/shares stats, comments & replies, account history, search, verified owners |
| [WeChat Channels](https://feedmcp.com/apis/wechat_channels/?utm_source=github) | 7 | $0.015 | Profiles, videos, search, comments & replies, live replays |
| [WeChat Search](https://feedmcp.com/apis/wechat/?utm_source=github) | 3 | $0.02 | Account search (MP/Channels/Mini Programs), WeChat Index, search suggestions |
| [Weibo](https://feedmcp.com/apis/weibo/?utm_source=github) | 8 | $0.002 | Hot search trends, posts, comments & replies, users, search |
| [Zhihu](https://feedmcp.com/apis/zhihu/?utm_source=github) | 10 | $0.002 | Hot list, search, questions, answers, comments & replies, users |
| [Bilibili](https://feedmcp.com/apis/bilibili/?utm_source=github) | 8 | $0.002 | Videos, comments & replies, creators, uploads, search, trending |

Full live price book: [feedmcp.com/prices.json](https://feedmcp.com/prices.json) · OpenAPI 3.1: [feedmcp.com/openapi.json](https://feedmcp.com/openapi.json)

---

## Agent & Protocol Discovery

FeedMCP implements standard agent discovery endpoints:
- `https://feedmcp.com/llms.txt` & `https://feedmcp.com/zh/llms.txt`
- `https://feedmcp.com/agents.md` & `https://feedmcp.com/auth.md`
- `https://feedmcp.com/.well-known/api-catalog` (RFC 9727)
- `https://feedmcp.com/.well-known/ard.json` & `https://feedmcp.com/.well-known/ai-catalog.json` (Agentic Resource Discovery)
- `https://feedmcp.com/.well-known/mcp/server-card.json` (MCP Server Card)
- `https://feedmcp.com/.well-known/agent-skills/index.json` (Agent Skills Discovery v0.2.0)
- `Accept: text/markdown` content negotiation (with YAML frontmatter and `x-markdown-tokens`) supported on every public page
- Browse by capability: [Comments API](https://feedmcp.com/roles/comments/?utm_source=github) · [Video Transcripts API](https://feedmcp.com/roles/transcripts/?utm_source=github) · [Trending & Index API](https://feedmcp.com/roles/trends/?utm_source=github) · [Ad Libraries API](https://feedmcp.com/roles/ads/?utm_source=github) · [Creator Rate Cards API](https://feedmcp.com/roles/creators/?utm_source=github)
- Side-by-side comparison: [Best Social Media Data APIs & MCP Servers (2026)](https://feedmcp.com/compare/best-social-media-data-apis/?utm_source=github) · [TikHub vs FeedMCP](https://feedmcp.com/compare/tikhub-vs-feedmcp/?utm_source=github)

---

## Full Documentation Mirror (`docs/`)

All 700+ English and Chinese documentation pages (21 platform MCP guides, 193 endpoint references, 12 AI client setup guides, 56 troubleshooting answers, comparisons, and OpenAPI/prices specs) are mirrored directly in this repository:

- **[All 193 Endpoints Single-Page Reference (`docs/reference.md`)](./docs/reference.md)** · **[Apifox Chinese Interactive Docs (`feedmcp.apifox.cn`)](https://feedmcp.apifox.cn)**
- **[English Documentation Index (`docs/README.md`)](./docs/README.md)** · **[中文完整文档索引 (`docs/zh/README.md`)](./docs/zh/README.md)**
- Popular MCP guides: [Xiaohongshu (RedNote)](./docs/zh/mcp/xiaohongshu.md) · [Douyin & Xingtu](./docs/zh/mcp/douyin.md) · [WeChat Official Accounts](./docs/zh/mcp/wechat_mp.md) · [Weibo](./docs/zh/mcp/weibo.md) · [Bilibili](./docs/zh/mcp/bilibili.md) · [TikTok](./docs/mcp/tiktok.md) · [YouTube](./docs/mcp/youtube.md) · [Instagram](./docs/mcp/instagram.md) · [X (Twitter)](./docs/mcp/x.md) · [LinkedIn](./docs/mcp/linkedin.md)
- Client integration guides: [DeepSeek](./docs/zh/integrations/deepseek.md) · [Claude Code](./docs/integrations/claude-code.md) · [Cursor](./docs/integrations/cursor.md) · [Codex](./docs/integrations/codex.md) · [WorkBuddy](./docs/zh/integrations/workbuddy.md) · [Cherry Studio](./docs/zh/integrations/cherry-studio.md) · [Dify & n8n](./docs/integrations/dify-n8n.md)
- Machine specs: [`docs/agents.md`](./docs/agents.md) · [`docs/llms.txt`](./docs/llms.txt) · [`docs/zh/llms.txt`](./docs/zh/llms.txt) · [`docs/openapi.json`](./docs/openapi.json) · [`docs/prices.json`](./docs/prices.json)

---

## Official Ecosystem Plugins & Vertical Open-Source Tools

### Ecosystem Plugins & SDK Integrations
- **[`@feedmcp/dsh`](./packages/dsh)** — DeepSeek Harness (DSH) official MCP + Skill plugin
- **[FeedMCP/feedmcp-mcp](https://github.com/FeedMCP/feedmcp-mcp)** — Local stdio MCP bridge (`npx -y @feedmcp/mcp`) for Claude Desktop, Cursor, Cherry Studio, Cline & Gemini CLI
- **[FeedMCP/codex-feedmcp](https://github.com/FeedMCP/codex-feedmcp)** — OpenAI Codex plugin (`.codex-plugin` + `.mcp.json` + skill)
- **[FeedMCP/langchain-feedmcp](https://github.com/FeedMCP/langchain-feedmcp)** — Python LangChain & LangGraph tools (`FeedMCPToolkit`)
- **[FeedMCP/n8n-nodes-feedmcp](https://github.com/FeedMCP/n8n-nodes-feedmcp)** — n8n community node covering Xiaohongshu, Douyin, WeChat, global platforms & all 193 endpoints
- **[FeedMCP/dify-plugin-feedmcp](https://github.com/FeedMCP/dify-plugin-feedmcp)** — Dify 1.0 plugin with 17 ready-to-use tools + universal endpoint caller

### Vertical Open-Source Export CLIs & Free No-Login Browser Tools
- **[FeedMCP/xiaohongshu-comments-export](https://github.com/FeedMCP/xiaohongshu-comments-export)** — 小红书笔记评论与楼中楼一键导出 Excel / CSV · **[免费网页版免登录试导](https://feedmcp.com/zh/tools/xiaohongshu-comment-export/?utm_source=github-feedmcp)**
- **[FeedMCP/douyin-comments-export](https://github.com/FeedMCP/douyin-comments-export)** — 抖音视频评论与楼中楼一键导出 Excel / CSV · **[免费网页版免登录试导](https://feedmcp.com/zh/tools/douyin-comment-export/?utm_source=github-feedmcp)**
- **[FeedMCP/douyin-user-videos-export](https://github.com/FeedMCP/douyin-user-videos-export)** — 抖音博主全部历史作品批量导出 Excel / CSV（含星图报价） · **[免费网页版免登录试导](https://feedmcp.com/zh/tools/douyin-creator-videos-export/?utm_source=github-feedmcp)**
- **[FeedMCP/bilibili-comments-export](https://github.com/FeedMCP/bilibili-comments-export)** — B 站视频评论与楼中楼一键导出 Excel / CSV · **[免费网页版免登录试导](https://feedmcp.com/zh/tools/bilibili-comment-export/?utm_source=github-feedmcp)**
- **[FeedMCP/wechat-article-export](https://github.com/FeedMCP/wechat-article-export)** — 微信公众号历史文章批量导出 Markdown / CSV / Excel（含阅读/点赞/在看） · **[免费网页版免登录试导](https://feedmcp.com/zh/tools/wechat-article-export/?utm_source=github-feedmcp)**
- **[FeedMCP/wechat-rss](https://github.com/FeedMCP/wechat-rss)** — 微信公众号免扫码转标准 RSS 2.0 / OPML · **[免费微信指数查询](https://feedmcp.com/zh/tools/wechat-index/?utm_source=github-feedmcp)** · **[全网 6 大平台实时热搜](https://feedmcp.com/zh/tools/hot-search/?utm_source=github-feedmcp)**
- **[FeedMCP/xiaohongshu-mcp](https://github.com/FeedMCP/xiaohongshu-mcp)** — 小红书（含蒲公英）免登录 MCP 配置与笔记/评论/博主检索 CLI
- **[FeedMCP/douyin-api](https://github.com/FeedMCP/douyin-api)** — 抖音视频/评论/热榜 + 星图达人报价 + 巨量算数趋势指数 CLI & 示例
- **[FeedMCP/wechat-api](https://github.com/FeedMCP/wechat-api)** — 微信公众号 + 微信视频号 + 微信指数公开数据工具集
- **[FeedMCP/zimeiti-skills](https://github.com/FeedMCP/zimeiti-skills)** — 6 套自媒体/增长运营 Agent Skills（爆款选题、评论痛点、达人背调、竞品广告、公众号归档、视频字幕拆解）

---

## License

MIT — see [LICENSE](./LICENSE). Support: [support@feedmcp.com](mailto:support@feedmcp.com).
