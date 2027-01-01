---
title: "Windsurf 接入小红书、抖音、公众号 MCP 配置教程 | FeedMCP"
description: "在 Windsurf（Cascade）中配置 FeedMCP 远程 MCP 地址，即可直接在编辑器里让 AI 调取 45 个平台的公开数据并自动落地代码或报告。"
canonical: "https://feedmcp.com/zh/integrations/windsurf/"
---
[客户端接入](../integrations.md) / Windsurf


# Windsurf 接入小红书、抖音、公众号 MCP 配置教程

在 Windsurf（Cascade）中配置 FeedMCP 远程 MCP 地址，即可直接在编辑器里让 AI 调取 45 个平台的公开数据并自动落地代码或报告。

| 项目 | 说明 |
| --- | --- |
| 支持方式 | 原生远程 MCP（`mcp_config.json`） |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| 覆盖范围 | 45 个平台 · 311 个接口 |
| 计费 | 按次付费（$0.0005 起），失败不收费，注册送 $0.10（$10 起充，支持微信支付和支付宝） |

## 接入步骤

### 1. 拿一把带花费上限的 API Key

前往 [控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) 用邮箱注册（送 $0.10 试用额度，不用绑卡），新建一把专门给 Windsurf 使用的 API Key（`fmk_live_…`）并设置花费上限。

### 2. 在 Windsurf 中填入 FeedMCP 配置

打开 Windsurf Settings → Cascade → MCP Servers，编辑 `~/.codeium/windsurf/mcp_config.json`：

```json
{
  "mcpServers": {
    "feedmcp": {
      "serverUrl": "https://api.feedmcp.com/mcp",
      "headers": {
        "Authorization": "Bearer fmk_live_你的Key"
      }
    }
  }
}
```

### 3. 验证连通性

点击刷新 MCP 列表，看到 `feedmcp` 下出现 4 个工具即配置成功。

## 第一次对话可以这样问

| 可以直接复制的问题 | 预计花费 |
| --- | --- |
| 用 FeedMCP 查一下 B 站今天热门榜前 10 和对应 UP 主信息 | 1 次调用，$0.003 |
| 帮我查一下竞品公司在 LinkedIn 广告库里正在投的广告 | 1 次调用，$0.006 |
| 读取这篇小红书笔记和前两页评论，总结用户最关心的参数 | 3 次调用，$0.06 |

## 注意事项

记得在控制台为 Windsurf 单独建一把带上限的 API Key，方便区分用量。

## 常见问题

### Windsurf 接 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0005 起（大多数平台 $0.003/次，小红书和微信 $0.03/次），失败调用不收费。注册送 $0.10 试用额度。

### 怎么防止 Windsurf 自动调用把余额花超？

在控制台给这把 Key 设总花费上限，花到上限后自动停止；同时在请求或 MCP 调用中传 `X-Max-Price` / `max_price` 限制单次上限。

### 在 Windsurf 里能读哪些平台的数据？

全部 45 个平台、311 个接口：TikTok、YouTube、Instagram、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Meta 广告库、Google 广告透明中心、小红书、抖音、快手、微信公众号、视频号、微信搜一搜、微博、知乎、B 站、京东、淘宝、1688、拼多多、闲鱼、得物、亚马逊、eBay、Etsy、Temu、Shopee、速卖通、沃尔玛、阿里国际站、Google 购物、Shopify、Google 搜索、Google 趋势、Similarweb、Ahrefs、Semrush、SEO 关键词和外链、网页检测、AI 回答。见[全部接口](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)。

## 其他 AI 客户端接入

- [Claude Code](https://feedmcp.com/zh/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（Streamable HTTP）
- [Claude（Desktop / Web）](https://feedmcp.com/zh/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP 服务器（Streamable HTTP）
- [Cursor](https://feedmcp.com/zh/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.cursor/mcp.json`）
- [OpenAI Codex CLI](https://feedmcp.com/zh/integrations/codex/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.codex/config.toml`）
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

网页版: https://feedmcp.com/zh/integrations/windsurf/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations
