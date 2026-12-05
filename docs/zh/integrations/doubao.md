---
title: "怎么把社媒数据接进 豆包 / 扣子（Coze）（FeedMCP 接入指南） | FeedMCP"
description: "通过扣子（Coze）自定义插件导入 FeedMCP 的 `/openapi.json` 或配置单个 HTTP API 工具，即可让豆包智能体和 Coze 工作流稳定获取小红书、抖音、公众号、TikTok 等 21 个平台的实时公开数据。"
canonical: "https://feedmcp.com/zh/integrations/doubao/"
---
[客户端接入](../integrations.md) / 豆包 / 扣子（Coze）


# 怎么把社媒数据接进 豆包 / 扣子（Coze）（FeedMCP 接入指南）

通过扣子（Coze）自定义插件导入 FeedMCP 的 `/openapi.json` 或配置单个 HTTP API 工具，即可让豆包智能体和 Coze 工作流稳定获取小红书、抖音、公众号、TikTok 等 21 个平台的实时公开数据。

| 项目 | 说明 |
| --- | --- |
| 支持方式 | 扣子（Coze）插件 / OpenAPI 导入 + MCP |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| 覆盖范围 | 21 个平台 · 193 个接口 |
| 计费 | 按次付费（$0.0003 起），失败不收费，注册送 $0.10 |

## 接入步骤

### 1. 拿一把带花费上限的 API Key

前往 [控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) 用邮箱注册（送 $0.10 试用额度，不用绑卡），新建一把专门给 豆包 / 扣子（Coze） 使用的 API Key（`fmk_live_…`）并设置花费上限。

### 2. 在 豆包 / 扣子（Coze） 中填入 FeedMCP 配置

1. 在扣子（Coze）工作空间中进入 **资源库 → 插件 → 创建插件（基于已有服务 / OpenAPI JSON）**。
2. 服务 Base URL 填 `https://api.feedmcp.com`，鉴权方式选 **Service / Header**，Header 名填 `Authorization`，值填 `Bearer fmk_live_你的Key`。
3. 导入 `https://feedmcp.com/openapi.json`（或按需勾选你需要的几个核心接口，如 `douyin.trends.list`、`xiaohongshu.notes.search`、`wechat_mp.articles.get`）。
4. 调试通过后发布插件，添加到你的豆包/扣子 Bot 或工作流节点中即可。

### 3. 验证连通性

在 Coze 插件调试页直接运行 `GET /v1/douyin/trends/list`（$0.002），返回 `code: "ok"` 即接通。

## 第一次对话可以这样问

| 可以直接复制的问题 | 预计花费 |
| --- | --- |
| 每天早上自动拉取抖音、小红书、微博热点并推到飞书群 | 工作流自动执行 |
| 输入任意公众号链接，自动抓取正文+阅读点赞并生成 300 字拆解卡片 | 2 次调用，$0.04 |
| 输入任意抖音视频链接，自动抓取前 3 页评论并输出舆情报告 | 3 次调用，$0.006 |

## 注意事项

在 Coze 工作流中建议同时加上请求头 `X-Max-Price`，防止工作流循环节点意外触发高价接口。

## 常见问题

### 豆包 / 扣子（Coze） 接 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0003 起（大多数平台 $0.002/次，小红书和微信 $0.02/次），失败调用不收费。注册送 $0.10 试用额度。

### 怎么防止 豆包 / 扣子（Coze） 自动调用把余额花超？

在控制台给这把 Key 设总花费上限，花到上限后自动停止；同时在请求或 MCP 调用中传 `X-Max-Price` / `max_price` 限制单次上限。

### 在 豆包 / 扣子（Coze） 里能读哪些平台的数据？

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
- [WorkBuddy](https://feedmcp.com/zh/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或 `agents.md` 自动配置
- [通义千问（Qwen / 百炼 / 千问办公）](https://feedmcp.com/zh/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或百炼自定义 HTTP 工具
- [Dify 与 n8n 自动化工作流](https://feedmcp.com/zh/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：OpenAPI 导入 / HTTP Request 节点 / MCP 节点

---

网页版: https://feedmcp.com/zh/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations
