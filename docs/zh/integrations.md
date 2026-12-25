---
title: "小红书、抖音、公众号 MCP 配置教程：ChatGPT、Claude、Cursor、DeepSeek、WorkBuddy、Cherry Studio | FeedMCP"
description: "把小红书、抖音、公众号等 21 平台社媒数据接进 15 个主流 AI 客户端、工作流和接口调试工具（ChatGPT/Claude OAuth 免 Key、Cursor、Cherry Studio、DeepSeek、WorkBuddy、豆包工作、扣子、千问、Dify、n8n、Postman、Apifox），含中国大陆网络连接说明。"
canonical: "https://feedmcp.com/zh/integrations/"
---
# AI 客户端接入小红书、抖音、公众号 MCP 配置教程

把 FeedMCP 的远程 MCP（`https://api.feedmcp.com/mcp`，ChatGPT / Claude / 豆包工作支持 OAuth 免 Key 登录）或 OpenAPI（`https://feedmcp.com/openapi.json`）接入你正在用的 AI 客户端，就能用自然语言读取小红书、抖音、微信公众号、B站、知乎、微博、TikTok、YouTube 等 21 个社媒平台的 194 个公开数据接口。Cherry Studio、DeepSeek、WorkBuddy、豆包工作、扣子、通义千问、Dify/n8n 专页均附带**中国大陆网络访问与连接说明**。

| 客户端 / 工具 | 接入方式 | 接入指南 |
| --- | --- | --- |
| Claude Code | 原生远程 MCP（Streamable HTTP） | [查看步骤 →](https://feedmcp.com/zh/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| Claude（Desktop / Web） | 远程 MCP 服务器（Streamable HTTP） | [查看步骤 →](https://feedmcp.com/zh/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| Cursor | 原生远程 MCP（`~/.cursor/mcp.json`） | [查看步骤 →](https://feedmcp.com/zh/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| OpenAI Codex CLI | 原生远程 MCP（`~/.codex/config.toml`） | [查看步骤 →](https://feedmcp.com/zh/integrations/codex/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| Windsurf | 原生远程 MCP（`mcp_config.json`） | [查看步骤 →](https://feedmcp.com/zh/integrations/windsurf/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| Google Antigravity | 原生远程 MCP（`mcp_config.json` 或 `agy mcp add`） | [查看步骤 →](https://feedmcp.com/zh/integrations/antigravity/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| Cherry Studio | 可视化远程 MCP（可流式传输的 HTTP） | [查看步骤 →](https://feedmcp.com/zh/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| ChatGPT（连接器 / Custom GPT Actions） | 远程 MCP 连接器（OAuth 登录），或 OpenAPI Actions 导入（`/openapi.json`） | [查看步骤 →](https://feedmcp.com/zh/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| DeepSeek | MCP 客户端（Cherry Studio / Cline）或 Function Calling | [查看步骤 →](https://feedmcp.com/zh/integrations/deepseek/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| WorkBuddy | 远程 MCP（Streamable HTTP）或 `agents.md` 自动配置 | [查看步骤 →](https://feedmcp.com/zh/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| 豆包工作 | 复制一段话发给豆包工作，或添加自定义连接器（HTTP / OAuth） | [查看步骤 →](https://feedmcp.com/zh/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| 扣子（Coze，现 TRAE 轻量版） | MCP 插件（资源库），或环境变量 + REST API（TRAE 编程轻量版） | [查看步骤 →](https://feedmcp.com/zh/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| 通义千问（Qwen / 百炼 / 千问办公） | 远程 MCP（Streamable HTTP）或百炼自定义 HTTP 工具 | [查看步骤 →](https://feedmcp.com/zh/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| Dify 与 n8n 自动化工作流 | Dify 插件（Marketplace 安装）/ OpenAPI 导入 / HTTP Request 节点 / MCP 节点 | [查看步骤 →](https://feedmcp.com/zh/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| Postman / Apifox | URL 导入 OpenAPI 3.1（`/openapi.json`） | [查看步骤 →](https://feedmcp.com/zh/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |

Trae、CodeBuddy、千问办公、通义灵码等国产客户端的配置，以及各家支持的登录方式，见[国产 AI 客户端兼容清单](https://feedmcp.com/zh/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)。

## 让 AI 自动帮你配好

如果你的 AI 编程助手可以联网读网页，直接把下面这句话贴给它：

> 读一下 https://feedmcp.com/agents.md，帮我在这个环境里接好 FeedMCP。

相关页面：[MCP 总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) · [定价](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) · [技术指南](https://feedmcp.com/zh/guides/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

---

网页版: https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site

---

> 在线文档：[https://feedmcp.com/zh/integrations/](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
