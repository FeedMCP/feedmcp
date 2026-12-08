---
title: "怎么把社媒数据接进 豆包工作（FeedMCP 接入指南） | FeedMCP"
description: "在豆包工作桌面端添加 FeedMCP 自定义连接器，通过浏览器登录授权，即可在工作任务中查询公开的社媒数据。"
canonical: "https://feedmcp.com/zh/integrations/doubao/"
---
[客户端接入](../integrations.md) / 豆包工作


# 怎么把社媒数据接进 豆包工作（FeedMCP 接入指南）

在豆包工作桌面端添加 FeedMCP 自定义连接器，通过浏览器登录授权，即可在工作任务中查询公开的社媒数据。

| 项目 | 说明 |
| --- | --- |
| 支持方式 | 桌面端自定义连接器（HTTP / OAuth） |
| MCP URL | `https://api.feedmcp.com/mcp` |
| 覆盖范围 | 21 个平台 · 193 个接口 |
| 计费 | 按次付费（$0.0003 起），失败不收费，注册送 $0.10 |

## 接入步骤

### 1. 在 豆包工作 中填入 FeedMCP 配置

1. 打开豆包工作桌面端，在插件或连接器页面选择「添加」→「新建自定义连接器」。
2. 名称填写 `FeedMCP`，传输类型选 `HTTP`，服务器 URL 填 `https://api.feedmcp.com/mcp`，自定义 Headers 留空后保存。
3. 点「去授权」，在浏览器登录 FeedMCP 并点「允许」，回到豆包工作启用连接器。

### 2. 验证连通性

新建一个「本地电脑」工作任务，启用 FeedMCP，先用免费的查找工具搜索「抖音热榜」，确认能看到接口和价格。

## 第一次对话可以这样问

| 可以直接复制的问题 | 预计花费 |
| --- | --- |
| 用 FeedMCP 看看今天抖音热榜，挑出三条适合做内容选题的热点 | 1 次调用，$0.002 |
| 用 FeedMCP 读取这篇公众号文章并总结观点（贴上链接） | 1 次调用，$0.02 |

## 注意事项

自定义连接器在桌面端的「本地电脑」模式使用。管理入口见[豆包工作帮助中心](https://www.doubao.com/work/docs/zh-cn/articles/705018132598-plugins)。

## 常见问题

### 豆包工作 接 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0003 起（大多数平台 $0.002/次，小红书和微信 $0.02/次），失败调用不收费。注册送 $0.10 试用额度。

### 怎么防止 豆包工作 自动调用把余额花超？

先让助手用免费的查找工具确认单价，再同意付费调用。调用 FeedMCP 时可以用 `max_price` 限制单次价格。

### 在 豆包工作 里能读哪些平台的数据？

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

---

> 在线文档：[https://feedmcp.com/zh/integrations/doubao/](https://feedmcp.com/zh/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)
