---
title: "怎么把社媒数据接进 Dify 与 n8n 自动化工作流（FeedMCP 接入指南） | FeedMCP"
description: "在 Dify 中可直接导入 `https://feedmcp.com/openapi.json` 生成自定义工具；在 n8n 中用标准 HTTP Request 节点或 MCP Client 节点即可定时监控社媒热榜、竞品广告、评论和公众号更新。"
canonical: "https://feedmcp.com/zh/integrations/dify-n8n/"
---
[客户端接入](../integrations.md) / Dify 与 n8n 自动化工作流


# 怎么把社媒数据接进 Dify 与 n8n 自动化工作流（FeedMCP 接入指南）

在 Dify 中可直接导入 `https://feedmcp.com/openapi.json` 生成自定义工具；在 n8n 中用标准 HTTP Request 节点或 MCP Client 节点即可定时监控社媒热榜、竞品广告、评论和公众号更新。

| 项目 | 说明 |
| --- | --- |
| 支持方式 | OpenAPI 导入 / HTTP Request 节点 / MCP 节点 |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| 覆盖范围 | 21 个平台 · 193 个接口 |
| 计费 | 按次付费（$0.0003 起），失败不收费，注册送 $0.10 |

## 接入步骤

### 1. 拿一把带花费上限的 API Key

前往 [控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) 用邮箱注册（送 $0.10 试用额度，不用绑卡），新建一把专门给 Dify 与 n8n 自动化工作流 使用的 API Key（`fmk_live_…`）并设置花费上限。

### 2. 在 Dify 与 n8n 自动化工作流 中填入 FeedMCP 配置

### Dify 接入
1. 进入 **工具 → 自定义 → 创建自定义工具**。
2. Schema 处点击「从 URL 导入」填写 `https://feedmcp.com/openapi.json`。
3. 鉴权选择 **API Key → Bearer**，填入 `fmk_live_你的Key`。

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

在 Dify 测试工具或在 n8n 点 Execute Node，返回 `code: "ok"` 且包含 `meta.billing` 即表示成功。

## 第一次对话可以这样问

| 可以直接复制的问题 | 预计花费 |
| --- | --- |
| 每早 9 点自动抓竞品 Meta + TikTok 新广告，用 LLM 总结后发到飞书/Slack | 每天约 $0.008 |
| 监听 5 个行业公众号更新，有新文章自动抓正文和阅读数写入飞书多维表格 | 按新增文章扣费 |
| 每周自动拉取指定 TikTok Shop 商品差评，生成产品迭代周报 | 每周约 $0.02 |

## 注意事项

在定时工作流中**强烈建议带上 `Idempotency-Key`**（如用 n8n 的执行 ID + 节点名拼接），这样节点超时自动重试时 24 小时内绝不会重复扣费。

## 常见问题

### Dify 与 n8n 自动化工作流 接 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0003 起（大多数平台 $0.002/次，小红书和微信 $0.02/次），失败调用不收费。注册送 $0.10 试用额度。

### 怎么防止 Dify 与 n8n 自动化工作流 自动调用把余额花超？

在控制台给这把 Key 设总花费上限，花到上限后自动停止；同时在请求或 MCP 调用中传 `X-Max-Price` / `max_price` 限制单次上限。

### 在 Dify 与 n8n 自动化工作流 里能读哪些平台的数据？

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
- [通义千问（Qwen / 百炼 / 千问办公）](https://feedmcp.com/zh/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或百炼自定义 HTTP 工具

---

网页版: https://feedmcp.com/zh/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations
