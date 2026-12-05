---
title: "怎么把社媒数据接进 DeepSeek（FeedMCP 接入指南） | FeedMCP"
description: "DeepSeek 网页版不支持直接加载外部 MCP，但通过 **Cherry Studio、Cursor、Cline、Roo Code 或 DeepSeek API Function Calling** 接入 FeedMCP，即可让 DeepSeek-V3/R1 直接读小红书、抖音、公众号、B 站和海外社媒数"
canonical: "https://feedmcp.com/zh/integrations/deepseek/"
---
[客户端接入](../integrations.md) / DeepSeek


# 怎么把社媒数据接进 DeepSeek（FeedMCP 接入指南）

DeepSeek 网页版不支持直接加载外部 MCP，但通过 **Cherry Studio、Cursor、Cline、Roo Code 或 DeepSeek API Function Calling** 接入 FeedMCP，即可让 DeepSeek-V3/R1 直接读小红书、抖音、公众号、B 站和海外社媒数据。

| 项目 | 说明 |
| --- | --- |
| 支持方式 | MCP 客户端（Cherry Studio / Cline）或 Function Calling |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| 覆盖范围 | 21 个平台 · 193 个接口 |
| 计费 | 按次付费（$0.0003 起），失败不收费，注册送 $0.10 |

## 接入步骤

### 1. 拿一把带花费上限的 API Key

前往 [控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) 用邮箱注册（送 $0.10 试用额度，不用绑卡），新建一把专门给 DeepSeek 使用的 API Key（`fmk_live_…`）并设置花费上限。

### 2. 在 DeepSeek 中填入 FeedMCP 配置

**方式一（零代码，推荐）**：在 [Cherry Studio](https://feedmcp.com/zh/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) 里配置 DeepSeek API Key，并添加 FeedMCP 远程 MCP（`https://api.feedmcp.com/mcp`），在对话里同时勾选 DeepSeek 模型和 FeedMCP 工具即可。

**方式二（代码调用）**：在 DeepSeek API 的 `tools` 里注册需要调用的 FeedMCP HTTP 接口：

```python
import os, requests

def call_feedmcp(endpoint_id: str, params: dict, max_price: str = "0.02"):
    path = "/v1/" + endpoint_id.replace(".", "/")
    r = requests.get(
        f"https://api.feedmcp.com{path}",
        params=params,
        headers={
            "Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}",
            "X-Max-Price": max_price,
        },
        timeout=30,
    )
    return r.json()
```

### 3. 验证连通性

先调用一次免费的 `GET https://api.feedmcp.com/v1/catalog/search?q=小红书` 验证网络连通，再测试带 Key 调用 `$0.002` 热榜接口。

## 第一次对话可以这样问

| 可以直接复制的问题 | 预计花费 |
| --- | --- |
| 用 FeedMCP 查今天抖音、微博、知乎三个平台的热榜前 10，帮我提炼今日热点日报 | 3 次调用，$0.006 |
| 帮我搜小红书「家用咖啡机」热门笔记并总结不同价位段的痛点 | 1 次调用，$0.03 |
| 查一下这个公众号最近 10 篇文章的阅读点赞情况，分析哪类标题最容易爆 | 约 $0.22 |

## 注意事项

DeepSeek 配合 FeedMCP 极其适合做低成本批量中文社媒分析（例如批量分析 50 篇笔记评论或公众号文章，模型费和数据费都很便宜）。

## 常见问题

### DeepSeek 接 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0003 起（大多数平台 $0.002/次，小红书和微信 $0.02/次），失败调用不收费。注册送 $0.10 试用额度。

### 怎么防止 DeepSeek 自动调用把余额花超？

在控制台给这把 Key 设总花费上限，花到上限后自动停止；同时在请求或 MCP 调用中传 `X-Max-Price` / `max_price` 限制单次上限。

### 在 DeepSeek 里能读哪些平台的数据？

全部 21 个平台、193 个接口：TikTok、YouTube、Instagram、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Meta 广告库、Google 广告透明中心、小红书、抖音、快手、微信公众号、视频号、微信搜一搜、微博、知乎、B 站。见[全部接口](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)。

## 其他 AI 客户端接入

- [Claude Code](https://feedmcp.com/zh/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（Streamable HTTP）
- [Claude（Desktop / Web）](https://feedmcp.com/zh/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP 服务器（Streamable HTTP）
- [Cursor](https://feedmcp.com/zh/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.cursor/mcp.json`）
- [OpenAI Codex CLI](https://feedmcp.com/zh/integrations/codex/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.codex/config.toml`）
- [Windsurf](https://feedmcp.com/zh/integrations/windsurf/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`mcp_config.json`）
- [Cherry Studio](https://feedmcp.com/zh/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：可视化远程 MCP（可流式传输的 HTTP）
- [ChatGPT（连接器 / Custom GPT Actions）](https://feedmcp.com/zh/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP 连接器（OAuth 登录），或 OpenAPI Actions 导入（`/openapi.json`）
- [WorkBuddy](https://feedmcp.com/zh/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或 `agents.md` 自动配置
- [豆包 / 扣子（Coze）](https://feedmcp.com/zh/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：扣子（Coze）插件 / OpenAPI 导入 + MCP
- [通义千问（Qwen / 百炼 / 千问办公）](https://feedmcp.com/zh/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或百炼自定义 HTTP 工具
- [Dify 与 n8n 自动化工作流](https://feedmcp.com/zh/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：OpenAPI 导入 / HTTP Request 节点 / MCP 节点

---

网页版: https://feedmcp.com/zh/integrations/deepseek/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations
