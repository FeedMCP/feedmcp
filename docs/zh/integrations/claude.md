---
title: "Claude 接入小红书、抖音、公众号 MCP 配置教程（OAuth 免 Key） | FeedMCP"
description: "把 FeedMCP 添加到 Claude Desktop 或支持远程 MCP 的 Claude 客户端后，可直接用自然语言让 Claude 读小红书、抖音、公众号、TikTok、YouTube 和 X 公开数据。"
canonical: "https://feedmcp.com/zh/integrations/claude/"
---
[客户端接入](../integrations.md) / Claude（Desktop / Web）


# Claude 接入小红书、抖音、公众号 MCP 配置教程（OAuth 免 Key）

把 FeedMCP 添加到 Claude Desktop 或支持远程 MCP 的 Claude 客户端后，可直接用自然语言让 Claude 读小红书、抖音、公众号、TikTok、YouTube 和 X 公开数据。

| 项目 | 说明 |
| --- | --- |
| 支持方式 | 远程 MCP 服务器（Streamable HTTP） |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| 覆盖范围 | 45 个平台 · 311 个接口 |
| 计费 | 按次付费（$0.0005 起），失败不收费，注册送 $0.10（$10 起充，支持微信支付和支付宝） |

## 接入步骤

### 1. 拿一把带花费上限的 API Key

前往 [控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) 用邮箱注册（送 $0.10 试用额度，不用绑卡），新建一把专门给 Claude（Desktop / Web） 使用的 API Key（`fmk_live_…`）并设置花费上限。

### 2. 在 Claude（Desktop / Web） 中填入 FeedMCP 配置

**方式一：自定义连接器（推荐，不用 Key）**：Claude 网页版或桌面版 → **设置 → 连接器 → 添加自定义连接器**，地址填 `https://api.feedmcp.com/mcp`，点「连接」后在浏览器里登录 FeedMCP 并点「允许」。

**方式二：配置文件 + API Key**：在 Claude 配置文件（macOS 路径：`~/Library/Application Support/Claude/claude_desktop_config.json`）中通过 `mcp-remote` 桥接添加（去掉 `--header` 两项时，`mcp-remote` 也会走 OAuth 登录）：

```json
{
  "mcpServers": {
    "feedmcp": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://api.feedmcp.com/mcp",
        "--header",
        "Authorization: Bearer fmk_live_你的Key"
      ]
    }
  }
}
```

### 3. 验证连通性

重启 Claude Desktop 后，在输入框左下角工具列表里应能看到 `find`、`describe`、`call`、`account` 四个 FeedMCP 工具。

## 第一次对话可以这样问

| 可以直接复制的问题 | 预计花费 |
| --- | --- |
| 帮我读一下这篇微信公众号文章和前 20 条留言，总结核心观点和读者反对意见 | 2 次调用，共 $0.04 |
| 查一下这条 X 推文的完整对话串和引用转发，翻译成中文纪要 | 约 $0.003–$0.01 |
| 查一下我当前 FeedMCP 账户还剩多少余额 | 调用 account，免费 |

## 注意事项

不要把 API Key 发到聊天正文里；如果共享配置模板，请用环境变量或占位符替换。

## 常见问题

### Claude（Desktop / Web） 接 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0005 起（大多数平台 $0.003/次，小红书和微信 $0.03/次），失败调用不收费。注册送 $0.10 试用额度。

### 怎么防止 Claude（Desktop / Web） 自动调用把余额花超？

在控制台给这把 Key 设总花费上限，花到上限后自动停止；同时在请求或 MCP 调用中传 `X-Max-Price` / `max_price` 限制单次上限。

### 在 Claude（Desktop / Web） 里能读哪些平台的数据？

全部 45 个平台、311 个接口：TikTok、YouTube、Instagram、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Meta 广告库、Google 广告透明中心、小红书、抖音、快手、微信公众号、视频号、微信搜一搜、微博、知乎、B 站、京东、淘宝、1688、拼多多、闲鱼、得物、亚马逊、eBay、Etsy、Temu、Shopee、速卖通、沃尔玛、阿里国际站、Google 购物、Shopify、Google 搜索、Google 趋势、Similarweb、Ahrefs、Semrush、SEO 关键词和外链、网页检测、AI 回答。见[全部接口](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)。

## 其他 AI 客户端接入

- [Claude Code](https://feedmcp.com/zh/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（Streamable HTTP）
- [Cursor](https://feedmcp.com/zh/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.cursor/mcp.json`）
- [OpenAI Codex CLI](https://feedmcp.com/zh/integrations/codex/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.codex/config.toml`）
- [Windsurf](https://feedmcp.com/zh/integrations/windsurf/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`mcp_config.json`）
- [Google Antigravity](https://feedmcp.com/zh/integrations/antigravity/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`mcp_config.json` 或 `agy mcp add`）
- [Cherry Studio](https://feedmcp.com/zh/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：可视化远程 MCP（可流式传输的 HTTP）
- [ChatGPT（连接器 / Custom GPT Actions）](https://feedmcp.com/zh/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP 连接器（OAuth 登录），或 OpenAPI Actions 导入（`/openapi.json`）
- [DeepSeek](https://feedmcp.com/zh/integrations/deepseek/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：MCP 客户端（Cherry Studio / Cline）或 Function Calling
- [WorkBuddy](https://feedmcp.com/zh/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或 `agents.md` 自动配置
- [豆包工作](https://feedmcp.com/zh/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：复制一段话发给豆包工作，或添加自定义连接器（HTTP / OAuth）
- [扣子（Coze，现 TRAE 轻量版）](https://feedmcp.com/zh/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：MCP 插件（资源库），或环境变量 + REST API（TRAE 编程轻量版）
- [通义千问（Qwen / 百炼 / 千问办公）](https://feedmcp.com/zh/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或百炼自定义 HTTP 工具
- [Dify 与 n8n 自动化工作流](https://feedmcp.com/zh/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：Dify 插件（Marketplace 安装）/ OpenAPI 导入 / HTTP Request 节点 / MCP 节点
- [Postman / Apifox](https://feedmcp.com/zh/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：URL 导入 OpenAPI 3.1（`/openapi.json`）
- [国产 AI 客户端兼容清单](https://feedmcp.com/zh/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：Trae、CodeBuddy、千问办公、Dify、通义灵码等的配置对照

---

网页版: https://feedmcp.com/zh/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations
