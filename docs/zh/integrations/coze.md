---
title: "扣子（Coze）接入小红书、抖音、公众号 MCP 插件教程（现 TRAE 轻量版） | FeedMCP"
description: "扣子（coze.cn）在 2026 年 12 月 11 日更名为 TRAE 轻量版。能使用资源库的账号，可以「基于 MCP 服务创建插件」，把 FeedMCP 接成插件，在智能体和工作流里读小红书、抖音、公众号、B 站、知乎、微博等 45 个平台的公开数据；在 TRAE 编程轻量版里，把 Key 存成环境变量"
canonical: "https://feedmcp.com/zh/integrations/coze/"
---
[客户端接入](../integrations.md) / 扣子（Coze，现 TRAE 轻量版）


# 扣子（Coze）接入小红书、抖音、公众号 MCP 插件教程（现 TRAE 轻量版）

扣子（coze.cn）在 2026 年 12 月 11 日更名为 TRAE 轻量版。能使用资源库的账号，可以「基于 MCP 服务创建插件」，把 FeedMCP 接成插件，在智能体和工作流里读小红书、抖音、公众号、B 站、知乎、微博等 45 个平台的公开数据；在 TRAE 编程轻量版里，把 Key 存成环境变量，让 AI 写代码调用 FeedMCP 接口。

| 项目 | 说明 |
| --- | --- |
| 支持方式 | MCP 插件（资源库），或环境变量 + REST API（TRAE 编程轻量版） |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| 覆盖范围 | 45 个平台 · 311 个接口 |
| 计费 | 按次付费（$0.0005 起），失败不收费，注册送 $0.10（$10 起充，支持微信支付和支付宝） |

## 接入步骤

### 1. 拿一把带花费上限的 API Key

前往 [控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) 用邮箱注册（送 $0.10 试用额度，不用绑卡），新建一把专门给 扣子（Coze，现 TRAE 轻量版） 使用的 API Key（`fmk_live_…`）并设置花费上限。

### 2. 在 扣子（Coze，现 TRAE 轻量版） 中填入 FeedMCP 配置

**方式一：MCP 插件（能使用资源库的账号）**

1. 进入 **资源库**，点 **+ 资源 → 插件**，插件类型选 **MCP**（基于 MCP 服务创建）。
2. 插件 URL 填 `https://api.feedmcp.com/mcp`。
3. 在 **Header 列表** 里加一行：名称 `Authorization`，值 `Bearer fmk_live_你的Key`。
4. 保存后会自动同步 FeedMCP 的 4 个工具：`find`、`describe`、`call`、`account`。试运行通过后点 **发布**。
5. 在智能体编排页添加这个插件，或在工作流里加一个插件节点并选它。

**方式二：TRAE 编程轻量版**

1. 在 AI 编程环境右上角点 **➕ → 集成服务 → 环境变量 → 新建变量**，名称填 `FEEDMCP_API_KEY`（名称不能以 `COZE_` 开头），值填你的 Key。
2. 把下面这段话发给 AI，让它在代码里读这个变量并调用 FeedMCP：

> 从环境变量 FEEDMCP_API_KEY 读取 Key，按 https://feedmcp.com/agents.md 的说明调用 FeedMCP 的 REST API，先取今天的抖音热榜（`GET https://api.feedmcp.com/v1/douyin/trends/list`，请求头 `Authorization: Bearer` 加上 Key）。

### 3. 验证连通性

在插件试运行里先测免费的 `find`，`query` 填「抖音热榜」，能返回 `douyin.trends.list` 和单价 $0.003 就说明连通了；`account` 也是免费的。`call` 可以用 `douyin.trends.list` 测一次，花 $0.003。

## 中国大陆网络访问与连接说明

- **免本地爬虫与代理池**：`https://api.feedmcp.com/mcp` 与 `https://api.feedmcp.com/v1/*` 托管在 Cloudflare 全球边缘网络（标准 HTTPS 443 端口、无状态 Streamable HTTP）。小红书、抖音、公众号、B站、知乎、微博的数据获取全部在服务端完成，**无需本机运行爬虫、无需登录任何社媒账号，也无需自备住宅代理**。
- **1 秒验证本机连通性（免费、免 Key）**：配置前建议先运行一次免费状态探针确认当前网络出口延迟：

```bash
curl -i https://api.feedmcp.com/v1/catalog/status
```

- **连接超时 / TLS 复位排查**：若所在宽带、运营商出口或公司内网访问 Cloudflare 边缘节点存在偶发波动或超时：
  - **桌面客户端（Cherry Studio / WorkBuddy / 豆包工作）**：在客户端设置中启用系统代理或 HTTPS 代理，确保发往 `api.feedmcp.com` 的 Streamable HTTP 请求走同一稳定链路，且不要截断分块响应。
  - **API / 脚本 / 工作流（DeepSeek API / Dify / n8n / Qwen-Agent）**：建议将单次请求超时设为 **30 秒**（搜索类接口通常 2–8 秒返回），必要时配置 `HTTPS_PROXY`，并在失败重试时携带同一个 `Idempotency-Key`（24 小时内绝不重复扣费）。
- **国内友好计费与支付**：邮箱注册免绑卡送 **$0.10 免费试用额度**（最高 33 次 `$0.003` 接口）；在线自助 **$10 起充，支持微信支付和支付宝**，余额永不过期、超时与失败扣费 **$0.00**。

## 第一次对话可以这样问

| 可以直接复制的问题 | 预计花费 |
| --- | --- |
| 用 FeedMCP 看今天抖音热榜，挑 3 个适合做短视频的选题 | 1 次调用，$0.003 |
| 用 FeedMCP 读这篇公众号文章并总结观点（贴上链接） | 1 次调用，$0.03 |
| 工作流：每天早上 9 点拉微博热搜前 10，整理成选题日报 | 每天 $0.003 |

## 注意事项

- 插件里保存的是你自己的 Key，**别把这个插件上架到插件商店**，否则别人调用会花你的余额。给这把 Key 设好花费上限。
- 不建议把 `openapi.json` 整份导入成扣子插件：它有 311 个接口，而 MCP 插件只有 4 个工具，模型先用 `find` 找到接口再用 `call` 取数，更容易选对。

## 常见问题

### 扣子（Coze，现 TRAE 轻量版） 接 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0005 起（大多数平台 $0.003/次，小红书和微信 $0.03/次），失败调用不收费。注册送 $0.10 试用额度。

### 怎么防止 扣子（Coze，现 TRAE 轻量版） 自动调用把余额花超？

在控制台给这把 Key 设总花费上限，花到上限后自动停止；同时在请求或 MCP 调用中传 `X-Max-Price` / `max_price` 限制单次上限。

### 在 扣子（Coze，现 TRAE 轻量版） 里能读哪些平台的数据？

全部 45 个平台、311 个接口：TikTok、YouTube、Instagram、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Meta 广告库、Google 广告透明中心、小红书、抖音、快手、微信公众号、视频号、微信搜一搜、微博、知乎、B 站、京东、淘宝、1688、拼多多、闲鱼、得物、亚马逊、eBay、Etsy、Temu、Shopee、速卖通、沃尔玛、阿里国际站、Google 购物、Shopify、Google 搜索、Google 趋势、Similarweb、Ahrefs、Semrush、SEO 关键词和外链、网页检测、AI 回答。见[全部接口](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)。

### 在中国大陆网络环境下，扣子（Coze，现 TRAE 轻量版） 能正常连接 FeedMCP MCP 吗？

FeedMCP（`https://api.feedmcp.com/mcp`）托管在 Cloudflare 全球边缘网络（标准 HTTPS 443 端口），所有平台抓取均在云端完成，**不需要本机爬虫、小红书/抖音/公众号账号或住宅代理池**。配置前可先免费访问 `GET https://api.feedmcp.com/v1/catalog/status` 验证连通性；若当地运营商访问 Cloudflare 偶发波动或超时，在客户端开启系统代理/HTTPS 代理并将单次超时设为 30 秒即可（重试带同一个 `Idempotency-Key` 不重复扣费）。在线充值 $10 起，支持微信支付和支付宝。

## 其他 AI 客户端接入

- [Claude Code](https://feedmcp.com/zh/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（Streamable HTTP）
- [Claude（Desktop / Web）](https://feedmcp.com/zh/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP 服务器（Streamable HTTP）
- [Cursor](https://feedmcp.com/zh/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.cursor/mcp.json`）
- [OpenAI Codex CLI](https://feedmcp.com/zh/integrations/codex/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.codex/config.toml`）
- [Windsurf](https://feedmcp.com/zh/integrations/windsurf/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`mcp_config.json`）
- [Google Antigravity](https://feedmcp.com/zh/integrations/antigravity/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`mcp_config.json` 或 `agy mcp add`）
- [Cherry Studio](https://feedmcp.com/zh/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：可视化远程 MCP（可流式传输的 HTTP）
- [ChatGPT（连接器 / Custom GPT Actions）](https://feedmcp.com/zh/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP 连接器（OAuth 登录），或 OpenAPI Actions 导入（`/openapi.json`）
- [DeepSeek](https://feedmcp.com/zh/integrations/deepseek/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：MCP 客户端（Cherry Studio / Cline）或 Function Calling
- [WorkBuddy](https://feedmcp.com/zh/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或 `agents.md` 自动配置
- [豆包工作](https://feedmcp.com/zh/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：复制一段话发给豆包工作，或添加自定义连接器（HTTP / OAuth）
- [通义千问（Qwen / 百炼 / 千问办公）](https://feedmcp.com/zh/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或百炼自定义 HTTP 工具
- [Dify 与 n8n 自动化工作流](https://feedmcp.com/zh/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：Dify 插件（Marketplace 安装）/ OpenAPI 导入 / HTTP Request 节点 / MCP 节点
- [Postman / Apifox](https://feedmcp.com/zh/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：URL 导入 OpenAPI 3.1（`/openapi.json`）
- [国产 AI 客户端兼容清单](https://feedmcp.com/zh/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：Trae、CodeBuddy、千问办公、Dify、通义灵码等的配置对照

---

网页版: https://feedmcp.com/zh/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations
