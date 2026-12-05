---
title: "怎么把社媒数据接进 WorkBuddy（FeedMCP 接入指南） | FeedMCP"
description: "在 WorkBuddy 等办公/营销 AI Agent 中添加 FeedMCP 远程 MCP 地址（`https://api.feedmcp.com/mcp`），即可让 Agent 自动完成小红书选品、抖音达人筛选、公众号监测和海外广告库巡检。"
canonical: "https://feedmcp.com/zh/integrations/workbuddy/"
---
[客户端接入](../integrations.md) / WorkBuddy


# 怎么把社媒数据接进 WorkBuddy（FeedMCP 接入指南）

在 WorkBuddy 等办公/营销 AI Agent 中添加 FeedMCP 远程 MCP 地址（`https://api.feedmcp.com/mcp`），即可让 Agent 自动完成小红书选品、抖音达人筛选、公众号监测和海外广告库巡检。

| 项目 | 说明 |
| --- | --- |
| 支持方式 | 远程 MCP（Streamable HTTP）或 `agents.md` 自动配置 |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| 覆盖范围 | 21 个平台 · 193 个接口 |
| 计费 | 按次付费（$0.0003 起），失败不收费，注册送 $0.10 |

## 接入步骤

### 1. 拿一把带花费上限的 API Key

前往 [控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) 用邮箱注册（送 $0.10 试用额度，不用绑卡），新建一把专门给 WorkBuddy 使用的 API Key（`fmk_live_…`）并设置花费上限。

### 2. 在 WorkBuddy 中填入 FeedMCP 配置

在 WorkBuddy 的 MCP / 工具配置中添加自定义远程 MCP：

| 配置项 | 填写值 |
| --- | --- |
| 服务器名称 | `feedmcp` |
| 传输协议 | `Streamable HTTP` |
| 服务端地址（URL） | `https://api.feedmcp.com/mcp` |
| 请求头（Header） | `Authorization: Bearer fmk_live_你的Key` |

如果 Agent 支持自动阅读技能文档，也可以直接发给它这句话：

> 读一下 https://feedmcp.com/agents.md，帮我在这个环境里接好 FeedMCP。

### 3. 验证连通性

让 WorkBuddy 先调用免费的 `find` 工具搜索「抖音星图报价」，确认能返回 `douyin.xingtu.creators.rates.get` 及 `$0.04` 报价后再开始正式任务。

## 第一次对话可以这样问

| 可以直接复制的问题 | 预计花费 |
| --- | --- |
| 帮我查一下抖音巨量算数里「冲锋衣」近 30 天趋势和人群画像，输出成汇报表格 | 2 次调用，$0.008 |
| 拉取竞品小红书账号最近 10 篇笔记数据，算出互动率并总结爆款规律 | 1 次调用，$0.02 |
| 把这家竞品在 Meta 和 TikTok 广告库里正在投的广告整理成对比周报 | 2 次调用，$0.008 |

## 注意事项

非常适合市场、品牌、运营和跨境电商团队：建议给每个业务 Agent 单独建一把设好月度上限的 Key。

## 常见问题

### WorkBuddy 接 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0003 起（大多数平台 $0.002/次，小红书和微信 $0.02/次），失败调用不收费。注册送 $0.10 试用额度。

### 怎么防止 WorkBuddy 自动调用把余额花超？

在控制台给这把 Key 设总花费上限，花到上限后自动停止；同时在请求或 MCP 调用中传 `X-Max-Price` / `max_price` 限制单次上限。

### 在 WorkBuddy 里能读哪些平台的数据？

全部 21 个平台、193 个接口：TikTok、YouTube、Instagram、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Meta 广告库、Google 广告透明中心、小红书、抖音、快手、微信公众号、视频号、微信搜一搜、微博、知乎、B 站。见[全部接口](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)。

## 其他 AI 客户端接入

- [Claude Code](https://feedmcp.com/zh/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（Streamable HTTP）
- [Claude（Desktop / Web）](https://feedmcp.com/zh/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP 服务器（Streamable HTTP）
- [Cursor](https://feedmcp.com/zh/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.cursor/mcp.json`）
- [OpenAI Codex CLI](https://feedmcp.com/zh/integrations/codex/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.codex/config.toml`）
- [Windsurf](https://feedmcp.com/zh/integrations/windsurf/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`mcp_config.json`）
- [Cherry Studio](https://feedmcp.com/zh/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：可视化远程 MCP（可流式传输的 HTTP）
- [ChatGPT（连接器 / Custom GPT Actions）](https://feedmcp.com/zh/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP 连接器（OAuth 登录），或 OpenAPI Actions 导入（`/openapi.json`）
- [DeepSeek](https://feedmcp.com/zh/integrations/deepseek/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：MCP 客户端（Cherry Studio / Cline）或 Function Calling
- [豆包 / 扣子（Coze）](https://feedmcp.com/zh/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：扣子（Coze）插件 / OpenAPI 导入 + MCP
- [通义千问（Qwen / 百炼 / 千问办公）](https://feedmcp.com/zh/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或百炼自定义 HTTP 工具
- [Dify 与 n8n 自动化工作流](https://feedmcp.com/zh/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：OpenAPI 导入 / HTTP Request 节点 / MCP 节点

---

网页版: https://feedmcp.com/zh/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations
