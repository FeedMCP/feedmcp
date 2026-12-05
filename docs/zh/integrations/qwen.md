---
title: "怎么把社媒数据接进 通义千问（Qwen / 百炼 / 千问办公）（FeedMCP 接入指南） | FeedMCP"
description: "支持 MCP 的千问客户端与 Qwen-Agent 可直接配置 FeedMCP 远程 MCP（`https://api.feedmcp.com/mcp`）；在阿里云百炼或自建 Qwen 应用中也可通过 `/openapi.json` 一键注册社媒数据工具。"
canonical: "https://feedmcp.com/zh/integrations/qwen/"
---
[客户端接入](../integrations.md) / 通义千问（Qwen / 百炼 / 千问办公）


# 怎么把社媒数据接进 通义千问（Qwen / 百炼 / 千问办公）（FeedMCP 接入指南）

支持 MCP 的千问客户端与 Qwen-Agent 可直接配置 FeedMCP 远程 MCP（`https://api.feedmcp.com/mcp`）；在阿里云百炼或自建 Qwen 应用中也可通过 `/openapi.json` 一键注册社媒数据工具。

| 项目 | 说明 |
| --- | --- |
| 支持方式 | 远程 MCP（Streamable HTTP）或百炼自定义 HTTP 工具 |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| 覆盖范围 | 21 个平台 · 193 个接口 |
| 计费 | 按次付费（$0.0003 起），失败不收费，注册送 $0.10 |

## 接入步骤

### 1. 拿一把带花费上限的 API Key

前往 [控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) 用邮箱注册（送 $0.10 试用额度，不用绑卡），新建一把专门给 通义千问（Qwen / 百炼 / 千问办公） 使用的 API Key（`fmk_live_…`）并设置花费上限。

### 2. 在 通义千问（Qwen / 百炼 / 千问办公） 中填入 FeedMCP 配置

在 Qwen-Agent 或支持远程 MCP 的千问配置中加入：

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

若在阿里云百炼应用编排中使用 HTTP 工具，直接导入 `https://feedmcp.com/openapi.json` 并配置 `Authorization: Bearer fmk_live_…` 即可。

### 3. 验证连通性

让模型调用免费工具 `find` 搜索「小红书蒲公英」或调用 `GET /v1/catalog/prices`，验证工具连通后再执行正式取数。

## 第一次对话可以这样问

| 可以直接复制的问题 | 预计花费 |
| --- | --- |
| 帮我查一下小红书蒲公英上「胶原蛋白」的关键词热度和关联词 | 2 次调用，$0.08 |
| 把知乎上讨论「无线降噪耳机」的高赞回答拉 5 篇出来做横评总结 | 2 次调用，$0.004 |
| 查一下这个快手账号最近 10 条视频的数据表现 | 1 次调用，$0.02 |

## 注意事项

Qwen 系列模型对中文社媒（小红书、抖音、公众号、知乎、微博、B 站）的语义归纳能力很强，搭配 FeedMCP 很适合搭建国内品牌舆情与达人初筛助手。

## 常见问题

### 通义千问（Qwen / 百炼 / 千问办公） 接 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0003 起（大多数平台 $0.002/次，小红书和微信 $0.02/次），失败调用不收费。注册送 $0.10 试用额度。

### 怎么防止 通义千问（Qwen / 百炼 / 千问办公） 自动调用把余额花超？

在控制台给这把 Key 设总花费上限，花到上限后自动停止；同时在请求或 MCP 调用中传 `X-Max-Price` / `max_price` 限制单次上限。

### 在 通义千问（Qwen / 百炼 / 千问办公） 里能读哪些平台的数据？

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
- [豆包 / 扣子（Coze）](https://feedmcp.com/zh/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：扣子（Coze）插件 / OpenAPI 导入 + MCP
- [Dify 与 n8n 自动化工作流](https://feedmcp.com/zh/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：OpenAPI 导入 / HTTP Request 节点 / MCP 节点

---

网页版: https://feedmcp.com/zh/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations
