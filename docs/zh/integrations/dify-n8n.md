---
title: "Dify 插件与 n8n 接入小红书、抖音、公众号 API 与 MCP 工作流教程（含国内网络说明） | FeedMCP"
description: "在 Dify Marketplace 安装 FeedMCP 插件，填入 API Key，工作流和 Agent 就能直接查小红书、抖音、公众号、视频号等平台的公开数据。n8n 用 HTTP Request 或 MCP Client 节点接入，可以定时监控热榜、竞品广告、评论和公众号更新。"
canonical: "https://feedmcp.com/zh/integrations/dify-n8n/"
---
[客户端接入](../integrations.md) / Dify 与 n8n 自动化工作流


# Dify 插件与 n8n 接入小红书、抖音、公众号 API 与 MCP 工作流教程（含国内网络说明）

在 Dify Marketplace 安装 FeedMCP 插件，填入 API Key，工作流和 Agent 就能直接查小红书、抖音、公众号、视频号等平台的公开数据。n8n 用 HTTP Request 或 MCP Client 节点接入，可以定时监控热榜、竞品广告、评论和公众号更新。

| 项目 | 说明 |
| --- | --- |
| 支持方式 | Dify 插件（Marketplace 安装）/ OpenAPI 导入 / HTTP Request 节点 / MCP 节点 |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| 覆盖范围 | 21 个平台 · 194 个接口 |
| 计费 | 按次付费（$0.0005 起），失败不收费，注册送 $0.10（$10 起充支持支付宝） |

## 接入步骤

### 1. 拿一把带花费上限的 API Key

前往 [控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) 用邮箱注册（送 $0.10 试用额度，不用绑卡），新建一把专门给 Dify 与 n8n 自动化工作流 使用的 API Key（`fmk_live_…`）并设置花费上限。

### 2. 在 Dify 与 n8n 自动化工作流 中填入 FeedMCP 配置

### Dify：安装 FeedMCP 插件（推荐）
1. 打开 [Dify Marketplace 的 FeedMCP 插件页](https://marketplace.dify.ai/plugin/feedmcp/feedmcp)，点击安装，装到你的工作空间（需要 Dify 1.0 或更高版本）。
2. 进入 **集成 → 工具 → 工具插件**，打开「FeedMCP 社媒与内容数据」，填入 `fmk_live_你的Key` 并保存。Dify 会用免费接口验证 Key，不扣费。
3. 在工作流里添加工具节点，或在 Agent 的工具列表里添加，选择 FeedMCP 的工具。

插件自带 17 个工具：

| 平台 | 工具 |
| --- | --- |
| 小红书、蒲公英 | 搜索笔记、笔记详情、笔记评论、搜索博主、关键词热度 |
| 抖音、星图、巨量算数 | 搜索视频、视频评论、实时热榜、达人报价、关键词趋势指数 |
| 微信公众号、视频号 | 历史文章列表、文章正文、阅读点赞在看数据、搜索视频号视频 |
| YouTube | 提取视频字幕 |
| 全部 21 个平台 | 搜索接口与单价（免费）、调用任意接口（可用 `max_price` 限制单次花费） |

### Dify：导入 OpenAPI 或连接 MCP
- **OpenAPI**：进入 **集成 → 工具 → Swagger API** 新建工具，从 URL 导入 `https://feedmcp.com/openapi.json`，鉴权选 **API Key → Bearer**，填入 `fmk_live_你的Key`。
- **MCP**：进入 **集成 → 工具 → MCP** 添加服务器 `https://api.feedmcp.com/mcp`，可以用 OAuth 登录，不用填 Key。步骤见[国产 AI 客户端接入](https://feedmcp.com/zh/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations#dify)。

### n8n 接入
在 **HTTP Request** 节点配置：

| 字段 | 值 |
| --- | --- |
| Method | `GET` |
| URL | `https://api.feedmcp.com/v1/douyin/trends/list`（按需替换接口路径） |
| Authentication | Generic Credential Type → Header Auth |
| Header Name / Value | `Authorization` / `Bearer fmk_live_你的Key` |
| 推荐附加头 | `X-Max-Price: 0.02` 与 `Idempotency-Key: {{$execution.id}}` |

### 3. 验证连通性

在 Dify 里运行一次免费的「搜索 FeedMCP 接口与单价」工具，能返回接口和价格就表示插件装好了。在 n8n 点 Execute Node，返回 `code: "ok"` 且包含 `meta.billing` 即表示成功。

## 中国大陆网络访问与连接说明

- **免本地爬虫与代理池**：`https://api.feedmcp.com/mcp` 与 `https://api.feedmcp.com/v1/*` 托管在 Cloudflare 全球边缘网络（标准 HTTPS 443 端口、无状态 Streamable HTTP）。小红书、抖音、公众号、B站、知乎、微博的数据获取全部在服务端完成，**无需本机运行爬虫、无需登录任何社媒账号，也无需自备住宅代理**。
- **1 秒验证本机连通性（免费、免 Key）**：配置前建议先运行一次免费状态探针确认当前网络出口延迟：

```bash
curl -i https://api.feedmcp.com/v1/catalog/status
```

- **连接超时 / TLS 复位排查**：若所在宽带、运营商出口或公司内网访问 Cloudflare 边缘节点存在偶发波动或超时：
  - **桌面客户端（Cherry Studio / WorkBuddy / 豆包工作）**：在客户端设置中启用系统代理或 HTTPS 代理，确保发往 `api.feedmcp.com` 的 Streamable HTTP 请求走同一稳定链路，且不要截断分块响应。
  - **API / 脚本 / 工作流（DeepSeek API / Dify / n8n / Qwen-Agent）**：建议将单次请求超时设为 **30 秒**（搜索类接口通常 2–8 秒返回），必要时配置 `HTTPS_PROXY`，并在失败重试时携带同一个 `Idempotency-Key`（24 小时内绝不重复扣费）。
- **国内友好计费与支付**：邮箱注册免绑卡送 **$0.10 免费试用额度**（最高 33 次 `$0.003` 接口）；在线自助 **$10 起充并直接支持支付宝**，余额永不过期、超时与失败扣费 **$0.00**。

## 第一次对话可以这样问

| 可以直接复制的问题 | 预计花费 |
| --- | --- |
| 每早 9 点自动抓竞品 Meta + TikTok 新广告，用 LLM 总结后发到飞书/Slack | 每天约 $0.012 |
| 监听 5 个行业公众号更新，有新文章自动抓正文和阅读数写入飞书多维表格 | 按新增文章扣费 |
| 每周自动拉取指定 TikTok Shop 商品差评，生成产品迭代周报 | 每周约 $0.03 |

## 注意事项

在定时工作流中**强烈建议带上 `Idempotency-Key`**（如用 n8n 的执行 ID + 节点名拼接），这样节点超时自动重试时 24 小时内绝不会重复扣费。

## 常见问题

### Dify 与 n8n 自动化工作流 接 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0005 起（大多数平台 $0.003/次，小红书和微信 $0.03/次），失败调用不收费。注册送 $0.10 试用额度。

### 怎么防止 Dify 与 n8n 自动化工作流 自动调用把余额花超？

在控制台给这把 Key 设总花费上限，花到上限后自动停止；同时在请求或 MCP 调用中传 `X-Max-Price` / `max_price` 限制单次上限。

### 在 Dify 与 n8n 自动化工作流 里能读哪些平台的数据？

全部 21 个平台、194 个接口：TikTok、YouTube、Instagram、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Meta 广告库、Google 广告透明中心、小红书、抖音、快手、微信公众号、视频号、微信搜一搜、微博、知乎、B 站。见[全部接口](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)。

### 在中国大陆网络环境下，Dify 与 n8n 自动化工作流 能正常连接 FeedMCP MCP 吗？

FeedMCP（`https://api.feedmcp.com/mcp`）托管在 Cloudflare 全球边缘网络（标准 HTTPS 443 端口），所有平台抓取均在云端完成，**不需要本机爬虫、小红书/抖音/公众号账号或住宅代理池**。配置前可先免费访问 `GET https://api.feedmcp.com/v1/catalog/status` 验证连通性；若当地运营商访问 Cloudflare 偶发波动或超时，在客户端开启系统代理/HTTPS 代理并将单次超时设为 30 秒即可（重试带同一个 `Idempotency-Key` 不重复扣费）。在线充值 $10 起且直接支持支付宝。

### Dify 和扣子工作流里怎么调用小红书、抖音数据？

Dify 直接安装 [FeedMCP 插件](https://marketplace.dify.ai/plugin/feedmcp/feedmcp)，填入 API Key，在工作流里选「小红书：搜索笔记」「抖音：搜索视频」等工具。扣子把 FeedMCP 的 MCP 接成插件，或者用环境变量加 REST API，步骤见[扣子接入教程](https://feedmcp.com/zh/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)。两边用同一个账号的余额，失败的调用不扣费。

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
- [豆包工作](https://feedmcp.com/zh/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：桌面端自定义连接器（HTTP / OAuth）
- [扣子（Coze，现 TRAE 轻量版）](https://feedmcp.com/zh/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：MCP 插件（资源库），或环境变量 + REST API（TRAE 编程轻量版）
- [通义千问（Qwen / 百炼 / 千问办公）](https://feedmcp.com/zh/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或百炼自定义 HTTP 工具
- [Postman / Apifox](https://feedmcp.com/zh/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：URL 导入 OpenAPI 3.1（`/openapi.json`）
- [国产 AI 客户端兼容清单](https://feedmcp.com/zh/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：Trae、CodeBuddy、千问办公、Dify、通义灵码等的配置对照

---

网页版: https://feedmcp.com/zh/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations
