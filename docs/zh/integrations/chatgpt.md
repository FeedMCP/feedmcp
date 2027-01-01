---
title: "ChatGPT 接入小红书、抖音、公众号 MCP 配置教程（OAuth 免 Key） | FeedMCP"
description: "在 ChatGPT 中，首选添加 FeedMCP **远程 MCP 连接器（`https://api.feedmcp.com/mcp`，OAuth 2.1 一键登录点「允许」，不用填 API Key）**，也可通过 Custom GPT Actions 导入公开 OpenAPI 规范（`https://fee"
canonical: "https://feedmcp.com/zh/integrations/chatgpt/"
---
[客户端接入](../integrations.md) / ChatGPT（连接器 / Custom GPT Actions）


# ChatGPT 接入小红书、抖音、公众号 MCP 配置教程（OAuth 免 Key）

在 ChatGPT 中，首选添加 FeedMCP **远程 MCP 连接器（`https://api.feedmcp.com/mcp`，OAuth 2.1 一键登录点「允许」，不用填 API Key）**，也可通过 Custom GPT Actions 导入公开 OpenAPI 规范（`https://feedmcp.com/openapi.json`），直接读取小红书、抖音、公众号、TikTok 和 X 公开数据。

| 项目 | 说明 |
| --- | --- |
| 支持方式 | 远程 MCP 连接器（OAuth 登录），或 OpenAPI Actions 导入（`/openapi.json`） |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| 覆盖范围 | 45 个平台 · 311 个接口 |
| 计费 | 按次付费（$0.0005 起），失败不收费，注册送 $0.10（$10 起充，支持微信支付和支付宝） |

## 接入步骤

### 1. 拿一把带花费上限的 API Key

前往 [控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) 用邮箱注册（送 $0.10 试用额度，不用绑卡），新建一把专门给 ChatGPT（连接器 / Custom GPT Actions） 使用的 API Key（`fmk_live_…`）并设置花费上限。

### 2. 在 ChatGPT（连接器 / Custom GPT Actions） 中填入 FeedMCP 配置

**方式一：MCP 连接器（推荐，不用 Key）**

1. ChatGPT → **设置 → 应用与连接器（Apps & Connectors）→ 创建**（需要开启开发者模式）。
2. 地址填 `https://api.feedmcp.com/mcp`，认证选 **OAuth**，保存。
3. ChatGPT 会打开 FeedMCP 登录页：用邮箱验证码登录（新邮箱自动注册，送试用额度），确认授权的是 ChatGPT 后点「允许」。

**方式二：Custom GPT Actions**

1. 打开 ChatGPT → **探索 GPT → 创建（Create a GPT）→ 配置（Configure）→ Actions → Create new action**。
2. 认证方式（Authentication）选 **API Key → Bearer**，填入你的 `fmk_live_…`。
3. Schema 栏点击 **Import from URL** 填入 `https://feedmcp.com/openapi.json`（若超出 Custom GPT 单次 30 个操作上限，可只保留你常用的 10–25 个路径，例如小红书、抖音、公众号和 TikTok 核心接口）。
4. Privacy policy URL 填写 `https://feedmcp.com/privacy/` 并保存。

### 3. 验证连通性

在 GPT 预览区点测试一个 `$0.003` 接口（如 `douyin.trends.list` 或 `tiktok.trends.list`），返回 `code: "ok"` 即配置完成。

## 第一次对话可以这样问

| 可以直接复制的问题 | 预计花费 |
| --- | --- |
| 帮我查一下这篇小红书笔记的正文和评论，总结用户最常问的 5 个问题 | 2 次调用，$0.04 |
| 把今天抖音热榜前 10 拉出来，挑 3 个适合做口播短视频的话题 | 1 次调用，$0.003 |
| 查一下这条 TikTok 视频的字幕和前 20 条评论 | 2 次调用，$0.009 |

## 注意事项

MCP 连接器用 OAuth 登录，授权记录在[控制台的 API Key 页](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)显示为「OAuth 授权」，随时可以吊销；Custom GPT Actions 用 Bearer Key，建议单独建一把并设花费上限。

## 常见问题

### ChatGPT（连接器 / Custom GPT Actions） 接 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0005 起（大多数平台 $0.003/次，小红书和微信 $0.03/次），失败调用不收费。注册送 $0.10 试用额度。

### 怎么防止 ChatGPT（连接器 / Custom GPT Actions） 自动调用把余额花超？

在控制台给这把 Key 设总花费上限，花到上限后自动停止；同时在请求或 MCP 调用中传 `X-Max-Price` / `max_price` 限制单次上限。

### 在 ChatGPT（连接器 / Custom GPT Actions） 里能读哪些平台的数据？

全部 45 个平台、311 个接口：TikTok、YouTube、Instagram、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Meta 广告库、Google 广告透明中心、小红书、抖音、快手、微信公众号、视频号、微信搜一搜、微博、知乎、B 站、京东、淘宝、1688、拼多多、闲鱼、得物、亚马逊、eBay、Etsy、Temu、Shopee、速卖通、沃尔玛、阿里国际站、Google 购物、Shopify、Google 搜索、Google 趋势、Similarweb、Ahrefs、Semrush、SEO 关键词和外链、网页检测、AI 回答。见[全部接口](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)。

## 其他 AI 客户端接入

- [Claude Code](https://feedmcp.com/zh/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（Streamable HTTP）
- [Claude（Desktop / Web）](https://feedmcp.com/zh/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP 服务器（Streamable HTTP）
- [Cursor](https://feedmcp.com/zh/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.cursor/mcp.json`）
- [OpenAI Codex CLI](https://feedmcp.com/zh/integrations/codex/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.codex/config.toml`）
- [Windsurf](https://feedmcp.com/zh/integrations/windsurf/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`mcp_config.json`）
- [Google Antigravity](https://feedmcp.com/zh/integrations/antigravity/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`mcp_config.json` 或 `agy mcp add`）
- [Cherry Studio](https://feedmcp.com/zh/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：可视化远程 MCP（可流式传输的 HTTP）
- [DeepSeek](https://feedmcp.com/zh/integrations/deepseek/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：MCP 客户端（Cherry Studio / Cline）或 Function Calling
- [WorkBuddy](https://feedmcp.com/zh/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或 `agents.md` 自动配置
- [豆包工作](https://feedmcp.com/zh/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：复制一段话发给豆包工作，或添加自定义连接器（HTTP / OAuth）
- [扣子（Coze，现 TRAE 轻量版）](https://feedmcp.com/zh/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：MCP 插件（资源库），或环境变量 + REST API（TRAE 编程轻量版）
- [通义千问（Qwen / 百炼 / 千问办公）](https://feedmcp.com/zh/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或百炼自定义 HTTP 工具
- [Dify 与 n8n 自动化工作流](https://feedmcp.com/zh/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：Dify 插件（Marketplace 安装）/ OpenAPI 导入 / HTTP Request 节点 / MCP 节点
- [Postman / Apifox](https://feedmcp.com/zh/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：URL 导入 OpenAPI 3.1（`/openapi.json`）
- [国产 AI 客户端兼容清单](https://feedmcp.com/zh/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：Trae、CodeBuddy、千问办公、Dify、通义灵码等的配置对照

---

网页版: https://feedmcp.com/zh/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations
