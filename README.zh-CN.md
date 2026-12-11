# FeedMCP — 小红书、抖音、微博、公众号、B站、X、YouTube 公开帖子搜索与评论 REST API & MCP

[![FeedMCP MCP connector](https://glama.ai/mcp/connectors/com.feedmcp/mcp/badges/score.svg)](https://glama.ai/mcp/connectors/com.feedmcp/mcp)

[English README](./README.md) · [Apifox 中文在线调试](https://feedmcp.apifox.cn) · [193 接口单页速查](./docs/reference.md) · [官网](https://feedmcp.com/zh/?utm_source=github) · [接口与定价](https://feedmcp.com/zh/pricing/?utm_source=github) · [21 平台实时状态](https://feedmcp.com/zh/status/?utm_source=github) · [文档](https://feedmcp.com/zh/docs/?utm_source=github) · [AI 客户端接入](https://feedmcp.com/zh/integrations/?utm_source=github) · [中文 `llms.txt`](https://feedmcp.com/zh/llms.txt)

**官网 14 语种直达**：[简体中文](https://feedmcp.com/zh/?utm_source=github) · [English](https://feedmcp.com/?utm_source=github) · [繁體中文](https://feedmcp.com/zh-hant/?utm_source=github) · [日本語](https://feedmcp.com/ja/?utm_source=github) · [한국어](https://feedmcp.com/ko/?utm_source=github) · [Español](https://feedmcp.com/es/?utm_source=github) · [Português](https://feedmcp.com/pt/?utm_source=github) · [Français](https://feedmcp.com/fr/?utm_source=github) · [Deutsch](https://feedmcp.com/de/?utm_source=github) · [Русский](https://feedmcp.com/ru/?utm_source=github) · [Bahasa Indonesia](https://feedmcp.com/id/?utm_source=github) · [Tiếng Việt](https://feedmcp.com/vi/?utm_source=github) · [Türkçe](https://feedmcp.com/tr/?utm_source=github) · [Italiano](https://feedmcp.com/it/?utm_source=github)

**一把 API Key、一套统一返回格式，提供小红书、抖音、微博、微信公众号/视频号、B站（哔哩哔哩）、知乎、快手及 X（Twitter）、YouTube、TikTok、Instagram、Reddit、Telegram、四大广告库等 21 个平台（193 个公开接口）的公开帖子搜索、评论采集、跨平台舆情监控 REST API 与远程 MCP 服务。** 纯按次付费（每次 **$0.0003** 起，无月费、余额永不过期），失败、超时和对象不存在的调用**全部免费**。

> **说明**：FeedMCP（`feedmcp.com`）是托管式**社媒数据 MCP 服务器和 HTTP API**，与 GitHub 上用于解析 RSS 订阅源的开源项目 `feed-mcp` 无关。

---

## 核心特性

- **21 个平台、193 个接口统一 Schema**：海外平台（TikTok、YouTube、Instagram、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Meta/Google 广告库、TikTok Shop）与中国平台（小红书 + 蒲公英、抖音 + 星图 + 巨量算数、快手、微信公众号、视频号、微信搜一搜/微信指数、微博、知乎、B 站）全部统一字段格式。
- **按次付费，失败不收费**：大部分平台基础接口 **$0.002/次**，小红书详情/评论与公众号 **$0.02/次**（小红书搜索含双上游自动兜底 **$0.04/次**），X 引用/提及/对话串按条 **$0.0003/条**。新用户邮箱注册即送 **$0.10 试用额度**（无需绑卡）。
- **专为 AI Agent 设计的三层预算护栏**：单把 Key 可设总花费上限 + 单次请求 `X-Max-Price`/`max_price` + 24 小时 `Idempotency-Key` 幂等防重扣。
- **零账号风险**：只提供公开数据，不需要你的平台账号、Cookie 或本地代理池。

---

## 快速接入远程 MCP（`https://api.feedmcp.com/mcp`）

提供 4 个工具：`find`（免费找接口）、`describe`（免费看参数和价格）、`call`（调用取数）、`account`（查余额与 Key 上限）。

### ChatGPT / Claude（网页版 & 桌面版）OAuth 2.1 免 Key 接入
在自定义 MCP 连接器中直接填写 `https://api.feedmcp.com/mcp`，认证方式选 **OAuth**（标准 RFC 9728 / 8414 自动发现 + PKCE），浏览器邮箱验证码登录并点「允许」即可，**无需手动复制 API Key**。详见：[ChatGPT 与 Claude OAuth 接入小红书/抖音教程](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github)。

### Claude Code
```bash
claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp \
  --header "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Cursor（`~/.cursor/mcp.json`）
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

### DeepSeek Harness (DSH) 官方插件（`packages/dsh`）
```bash
dsh plugin --profile desktop add @feedmcp/dsh
```
详见 [`packages/dsh/README.md`](./packages/dsh/README.md)（自动接入远程 MCP 与 `feedmcp-data` 技能，环境变量 `FEEDMCP_API_KEY` 鉴权）。

更多客户端（Claude Desktop、Codex、Windsurf、Cherry Studio、ChatGPT Actions、DeepSeek、WorkBuddy、豆包/扣子、通义千问、Dify & n8n）见 [docs/mcp-setup.md](./docs/mcp-setup.md) 或 [feedmcp.com/zh/integrations/](https://feedmcp.com/zh/integrations/?utm_source=github)。

---

## Python SDK 与 CLI（零依赖）

```bash
pip install feedmcp-sdk
```

```python
from feedmcp import FeedMCPClient

client = FeedMCPClient()  # 自动读取环境变量 FEEDMCP_API_KEY

# 免费搜索接口（无需 Key）
print(client.find("小红书评论"))

# 带单次限价调用
res = client.call("douyin.trends.list", max_price="0.002")
print(res["data"]["items"][:5])
```

命令行：
```bash
feedmcp find "小红书 评论"
feedmcp describe xiaohongshu.notes.comments.list
feedmcp status
feedmcp call douyin.trends.list --max-price 0.002
```

---

## JavaScript / TypeScript SDK 与 CLI（零依赖）

```bash
npm install feedmcp
# 或直接免安装运行 CLI：
npx feedmcp find "抖音 热榜"
```

```js
import { FeedMCPClient } from "feedmcp";

const client = new FeedMCPClient();
const res = await client.call("tiktok.videos.comments.list", { id: "7700200904678559006" }, { maxPrice: "0.002" });
console.log(res.data.items, res.meta.billing);
```

---

## AI 协议发现与选型对比

FeedMCP 原生支持完整的 AI Agent 自动发现协议与纯文本协商：
- `https://feedmcp.com/zh/llms.txt` 与 `https://feedmcp.com/llms.txt`
- `https://feedmcp.com/agents.md` 与 `https://feedmcp.com/auth.md`
- `https://feedmcp.com/.well-known/api-catalog`（RFC 9727）
- `https://feedmcp.com/.well-known/ard.json` 与 `https://feedmcp.com/.well-known/ai-catalog.json`（ARD 智能体资源目录）
- `https://feedmcp.com/.well-known/mcp/server-card.json`（MCP 服务卡片）
- `https://feedmcp.com/.well-known/agent-skills/index.json`（Agent Skills 自动发现）
- 全站所有页面支持 `.md` 后缀与 `Accept: text/markdown` 原生内容协商（附带 YAML Frontmatter 与 `x-markdown-tokens`）
- 按数据类型浏览：[跨平台评论提取 API](https://feedmcp.com/zh/roles/comments/?utm_source=github) · [视频字幕/逐字稿提取 API](https://feedmcp.com/zh/roles/transcripts/?utm_source=github) · [全网实时热搜榜 API](https://feedmcp.com/zh/roles/trends/?utm_source=github) · [四大广告库 API](https://feedmcp.com/zh/roles/ads/?utm_source=github) · [星图与蒲公英达人报价 API](https://feedmcp.com/zh/roles/creators/?utm_source=github)
- 选型对比：[2026 社媒数据 API 与 MCP 哪家好（FeedMCP vs DataXAPI vs Qovia vs AIsa vs TikHub）](https://feedmcp.com/zh/compare/best-social-media-data-apis/?utm_source=github) · [TikHub 与 FeedMCP 对比](https://feedmcp.com/zh/compare/tikhub-vs-feedmcp/?utm_source=github)

---

## 仓库内完整中文文档镜像（`docs/zh/`）

本仓库已同步镜像官网全部 700+ 篇中英文文档（21 个平台 MCP 指南、193 个接口参数与定价文档、12 个 AI 客户端接入指南、56 篇常见报错与实操问答、竞品对比及 OpenAPI / 实时价格表）：

- **[全部 193 个接口单页速查表（`docs/reference.md`）](./docs/reference.md)** · **[Apifox 中文在线调试文档（`feedmcp.apifox.cn`）](https://feedmcp.apifox.cn)**
- **[中文完整文档总索引（`docs/zh/README.md`）](./docs/zh/README.md)** · **[English Docs Index（`docs/README.md`）](./docs/README.md)**
- Python 实战教程：[抖音搜索与评论 CSV](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github) · [小红书免 Cookie 评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github) · [B站视频搜索与三连/投币](https://feedmcp.com/zh/guides/bilibili-api-python/?utm_source=github) · [微博实时搜索与热搜](https://feedmcp.com/zh/guides/weibo-api-python/?utm_source=github) · [知乎回答全文与评论](https://feedmcp.com/zh/guides/zhihu-api-python/?utm_source=github) · [微信视频号搜索与回放](https://feedmcp.com/zh/guides/wechat-channels-api-python/?utm_source=github) · [电商选品热度](https://feedmcp.com/zh/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github) · [星图与蒲公英达人筛选](https://feedmcp.com/zh/guides/xingtu-pgy-creator-screening-api/?utm_source=github) · [品牌声量与微信指数](https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/?utm_source=github)
- 热门中文平台 MCP 文档：[小红书 + 蒲公英 MCP](./docs/zh/mcp/xiaohongshu.md) · [抖音 + 星图 + 巨量算数 MCP](./docs/zh/mcp/douyin.md) · [微信公众号 MCP](./docs/zh/mcp/wechat_mp.md) · [微信视频号 MCP](./docs/zh/mcp/wechat_channels.md) · [微博 MCP](./docs/zh/mcp/weibo.md) · [知乎 MCP](./docs/zh/mcp/zhihu.md) · [B 站 MCP](./docs/zh/mcp/bilibili.md) · [TikTok MCP](./docs/zh/mcp/tiktok.md)
- AI 客户端接入指南：[DeepSeek](./docs/zh/integrations/deepseek.md) · [WorkBuddy](./docs/zh/integrations/workbuddy.md) · [Claude Code](./docs/zh/integrations/claude-code.md) · [Cursor](./docs/zh/integrations/cursor.md) · [Codex](./docs/zh/integrations/codex.md) · [Cherry Studio](./docs/zh/integrations/cherry-studio.md) · [豆包 / 扣子](./docs/zh/integrations/doubao.md) · [Dify & n8n](./docs/zh/integrations/dify-n8n.md)
- 热门实操问答：[公众号导出历史文章与阅读数](./docs/zh/answers/export-wechat-mp-article-history.md) · [微信公众号 200013 限频替代方案](./docs/zh/answers/wechat-error-200013-rate-limit.md) · [小红书 461 / xsec_token 报错替代](./docs/zh/answers/xiaohongshu-error-461-xsec-token.md) · [2026 社媒数据 MCP 选型对比](./docs/zh/compare/best-social-media-data-apis.md)
- 机器可读规范：[`docs/agents.md`](./docs/agents.md) · [`docs/zh/llms.txt`](./docs/zh/llms.txt) · [`docs/openapi.json`](./docs/openapi.json) · [`docs/prices.json`](./docs/prices.json)

---

## 官方生态插件与开源垂直工具矩阵

### 生态插件包
- **[`@feedmcp/dsh`](./packages/dsh)** — DeepSeek Harness (DSH) 官方 MCP + Skill 插件
- **[FeedMCP/feedmcp-mcp](https://github.com/FeedMCP/feedmcp-mcp)** — 本地 stdio MCP 桥接服务（`npx -y @feedmcp/mcp`，适配 Claude Desktop / Cursor / Cherry Studio / Cline / Gemini CLI）
- **[FeedMCP/codex-feedmcp](https://github.com/FeedMCP/codex-feedmcp)** — OpenAI Codex 官方规范插件（含市场清单、MCP 配置与数据技能）
- **[FeedMCP/langchain-feedmcp](https://github.com/FeedMCP/langchain-feedmcp)** — Python LangChain & LangGraph 工具包（`FeedMCPToolkit`）
- **[FeedMCP/n8n-nodes-feedmcp](https://github.com/FeedMCP/n8n-nodes-feedmcp)** — n8n 社区节点（覆盖小红书/抖音/微信/海外社媒与全部 193 个接口）
- **[FeedMCP/dify-plugin-feedmcp](https://github.com/FeedMCP/dify-plugin-feedmcp)** — Dify 1.0 插件（内置 17 个高频工具 + 全部 193 接口通用调用）

### 高频开源工具与 Agent Skills
- **[FeedMCP/wechat-article-export](https://github.com/FeedMCP/wechat-article-export)** — 微信公众号历史文章批量导出 Markdown / CSV（含阅读/点赞/在看，适配 Obsidian / Notion）
- **[FeedMCP/xiaohongshu-mcp](https://github.com/FeedMCP/xiaohongshu-mcp)** — 小红书（含蒲公英）免登录 MCP 配置 + 笔记/评论/达人检索 CLI
- **[FeedMCP/douyin-api](https://github.com/FeedMCP/douyin-api)** — 抖音公开数据 + 星图达人报价 + 巨量算数趋势指数 CLI & 示例
- **[FeedMCP/wechat-api](https://github.com/FeedMCP/wechat-api)** — 微信公众号 + 微信视频号 + 微信指数公开数据 CLI
- **[FeedMCP/zimeiti-skills](https://github.com/FeedMCP/zimeiti-skills)** — 6 套自媒体与增长运营 Agent Skills（爆款选题、评论痛点、达人背调、竞品广告、公众号归档、视频字幕拆解）

---

## 开源协议与联系

MIT License — 见 [LICENSE](./LICENSE)。问题与需求反馈：[support@feedmcp.com](mailto:support@feedmcp.com)。
