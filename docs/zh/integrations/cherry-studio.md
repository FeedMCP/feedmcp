---
title: "怎么把社媒数据接进 Cherry Studio（FeedMCP 接入指南） | FeedMCP"
description: "Cherry Studio 原生支持 Streamable HTTP MCP，非常适合搭配 DeepSeek、Claude、GPT 或本地模型一起调用 FeedMCP，不用写任何代码即可让 AI 读小红书、抖音、公众号和海外社媒。"
canonical: "https://feedmcp.com/zh/integrations/cherry-studio/"
---
[客户端接入](../integrations.md) / Cherry Studio


# 怎么把社媒数据接进 Cherry Studio（FeedMCP 接入指南）

Cherry Studio 原生支持 Streamable HTTP MCP，非常适合搭配 DeepSeek、Claude、GPT 或本地模型一起调用 FeedMCP，不用写任何代码即可让 AI 读小红书、抖音、公众号和海外社媒。

| 项目 | 说明 |
| --- | --- |
| 支持方式 | 可视化远程 MCP（可流式传输的 HTTP） |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| 覆盖范围 | 21 个平台 · 193 个接口 |
| 计费 | 按次付费（$0.0003 起），失败不收费，注册送 $0.10 |

## 接入步骤

### 1. 拿一把带花费上限的 API Key

前往 [控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) 用邮箱注册（送 $0.10 试用额度，不用绑卡），新建一把专门给 Cherry Studio 使用的 API Key（`fmk_live_…`）并设置花费上限。

### 2. 在 Cherry Studio 中填入 FeedMCP 配置

在 Cherry Studio 界面中操作：
1. 打开 **设置 → MCP 服务器 → 添加服务器**。
2. 名称填 `FeedMCP`，类型选择 **可流式传输的 HTTP（Streamable HTTP）**。
3. URL 填写 `https://api.feedmcp.com/mcp`。
4. 请求头（Headers）填写：

```text
Authorization=Bearer fmk_live_你的Key
```

5. 保存并开启开关，在聊天窗口勾选启用 `FeedMCP` MCP 工具。

### 3. 验证连通性

保存后点工具列表图标，能看到 `find`、`describe`、`call`、`account` 四个工具即连通成功。

## 第一次对话可以这样问

| 可以直接复制的问题 | 预计花费 |
| --- | --- |
| 用 FeedMCP 帮我查一下小红书「露营装备」最火的 5 篇笔记 | 1 次调用，$0.03 |
| 查一下这篇微信公众号文章的阅读点赞数和前 20 条评论 | 2 次调用，$0.04 |
| 把今天抖音热搜前 10 和微博热搜前 10 做成一张选题对照表 | 2 次调用，$0.004 |

## 注意事项

搭配 DeepSeek-V3 / Claude Sonnet 等支持稳定工具调用（Function Calling）的模型效果最好。

## 常见问题

### Cherry Studio 接 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0003 起（大多数平台 $0.002/次，小红书和微信 $0.02/次），失败调用不收费。注册送 $0.10 试用额度。

### 怎么防止 Cherry Studio 自动调用把余额花超？

在控制台给这把 Key 设总花费上限，花到上限后自动停止；同时在请求或 MCP 调用中传 `X-Max-Price` / `max_price` 限制单次上限。

### 在 Cherry Studio 里能读哪些平台的数据？

全部 21 个平台、193 个接口：TikTok、YouTube、Instagram、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Meta 广告库、Google 广告透明中心、小红书、抖音、快手、微信公众号、视频号、微信搜一搜、微博、知乎、B 站。见[全部接口](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)。

## 其他 AI 客户端接入

- [Claude Code](https://feedmcp.com/zh/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（Streamable HTTP）
- [Claude（Desktop / Web）](https://feedmcp.com/zh/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP 服务器（Streamable HTTP）
- [Cursor](https://feedmcp.com/zh/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.cursor/mcp.json`）
- [OpenAI Codex CLI](https://feedmcp.com/zh/integrations/codex/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.codex/config.toml`）
- [Windsurf](https://feedmcp.com/zh/integrations/windsurf/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`mcp_config.json`）
- [ChatGPT（连接器 / Custom GPT Actions）](https://feedmcp.com/zh/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP 连接器（OAuth 登录），或 OpenAPI Actions 导入（`/openapi.json`）
- [DeepSeek](https://feedmcp.com/zh/integrations/deepseek/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：MCP 客户端（Cherry Studio / Cline）或 Function Calling
- [WorkBuddy](https://feedmcp.com/zh/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或 `agents.md` 自动配置
- [豆包 / 扣子（Coze）](https://feedmcp.com/zh/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：扣子（Coze）插件 / OpenAPI 导入 + MCP
- [通义千问（Qwen / 百炼 / 千问办公）](https://feedmcp.com/zh/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或百炼自定义 HTTP 工具
- [Dify 与 n8n 自动化工作流](https://feedmcp.com/zh/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：OpenAPI 导入 / HTTP Request 节点 / MCP 节点

---

网页版: https://feedmcp.com/zh/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations
