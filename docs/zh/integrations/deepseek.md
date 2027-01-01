---
title: "DeepSeek 接入小红书、抖音、公众号 MCP 配置教程（含中国大陆网络说明） | FeedMCP"
description: "DeepSeek 网页版不支持直接加载外部 MCP，但通过 **Cherry Studio、Cursor、Cline、Roo Code 或 DeepSeek API Function Calling** 接入 FeedMCP，即可让 DeepSeek-V3/R1 直接读小红书、抖音、公众号、B 站和海外社媒数"
canonical: "https://feedmcp.com/zh/integrations/deepseek/"
---
[客户端接入](../integrations.md) / DeepSeek


# DeepSeek 接入小红书、抖音、公众号 MCP 配置教程（含中国大陆网络说明）

DeepSeek 网页版不支持直接加载外部 MCP，但通过 **Cherry Studio、Cursor、Cline、Roo Code 或 DeepSeek API Function Calling** 接入 FeedMCP，即可让 DeepSeek-V3/R1 直接读小红书、抖音、公众号、B 站和海外社媒数据。

| 项目 | 说明 |
| --- | --- |
| 支持方式 | MCP 客户端（Cherry Studio / Cline）或 Function Calling |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| 覆盖范围 | 45 个平台 · 311 个接口 |
| 计费 | 按次付费（$0.0005 起），失败不收费，注册送 $0.10（$10 起充，支持微信支付和支付宝） |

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

先调用一次免费的 `GET https://api.feedmcp.com/v1/catalog/search?q=小红书` 验证网络连通，再测试带 Key 调用 `$0.003` 热榜接口。

## 中国大陆网络访问与连接说明

- **免本地爬虫与代理池**：`https://api.feedmcp.com/mcp` 与 `https://api.feedmcp.com/v1/*` 托管在 Cloudflare 全球边缘网络（标准 HTTPS 443 端口、无状态 Streamable HTTP）。小红书、抖音、公众号、B站、知乎、微博的数据获取全部在服务端完成，**无需本机运行爬虫、无需登录任何社媒账号，也无需自备住宅代理**。
- **1 秒验证本机连通性（免费、免 Key）**：配置前建议先运行一次免费状态探针确认当前网络出口延迟：

```bash
curl -i https://api.feedmcp.com/v1/catalog/status
```

- **连接超时 / TLS 复位排查**：若所在宽带、运营商出口或公司内网访问 Cloudflare 边缘节点存在偶发波动或超时：
  - **桌面客户端（Cherry Studio / WorkBuddy / 豆包工作）**：在客户端设置中启用系统代理或 HTTPS 代理，确保发往 `api.feedmcp.com` 的 Streamable HTTP 请求走同一稳定链路，且不要截断分块响应。
  - **API / 脚本 / 工作流（DeepSeek API / Dify / n8n / Qwen-Agent）**：建议将单次请求超时设为 **30 秒**（搜索类接口通常 2–8 秒返回），必要时配置 `HTTPS_PROXY`，并在失败重试时携带同一个 `Idempotency-Key`（24 小时内绝不重复扣费）。
- **国内友好计费与支付**：邮箱注册免绑卡送 **$0.10 免费试用额度**（最高 33 次 `$0.003` 接口）；在线自助 **$10 起充，支持微信支付和支付宝**，余额永不过期、超时与失败扣费 **$0.00**。

## 第一次对话可以这样问

| 可以直接复制的问题 | 预计花费 |
| --- | --- |
| 用 FeedMCP 查今天抖音、微博、知乎三个平台的热榜前 10，帮我提炼今日热点日报 | 3 次调用，$0.006 |
| 帮我搜小红书「家用咖啡机」热门笔记并总结不同价位段的痛点 | 1 次调用，$0.04 |
| 查一下这个公众号最近 10 篇文章的阅读点赞情况，分析哪类标题最容易爆 | 约 $0.22 |

## 注意事项

DeepSeek 配合 FeedMCP 极其适合做低成本批量中文社媒分析（例如批量分析 50 篇笔记评论或公众号文章，模型费和数据费都很便宜）。

## 常见问题

### DeepSeek 接 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0005 起（大多数平台 $0.003/次，小红书和微信 $0.03/次），失败调用不收费。注册送 $0.10 试用额度。

### 怎么防止 DeepSeek 自动调用把余额花超？

在控制台给这把 Key 设总花费上限，花到上限后自动停止；同时在请求或 MCP 调用中传 `X-Max-Price` / `max_price` 限制单次上限。

### 在 DeepSeek 里能读哪些平台的数据？

全部 45 个平台、311 个接口：TikTok、YouTube、Instagram、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Meta 广告库、Google 广告透明中心、小红书、抖音、快手、微信公众号、视频号、微信搜一搜、微博、知乎、B 站、京东、淘宝、1688、拼多多、闲鱼、得物、亚马逊、eBay、Etsy、Temu、Shopee、速卖通、沃尔玛、阿里国际站、Google 购物、Shopify、Google 搜索、Google 趋势、Similarweb、Ahrefs、Semrush、SEO 关键词和外链、网页检测、AI 回答。见[全部接口](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)。

### 在中国大陆网络环境下，DeepSeek 能正常连接 FeedMCP MCP 吗？

FeedMCP（`https://api.feedmcp.com/mcp`）托管在 Cloudflare 全球边缘网络（标准 HTTPS 443 端口），所有平台抓取均在云端完成，**不需要本机爬虫、小红书/抖音/公众号账号或住宅代理池**。配置前可先免费访问 `GET https://api.feedmcp.com/v1/catalog/status` 验证连通性；若当地运营商访问 Cloudflare 偶发波动或超时，在客户端开启系统代理/HTTPS 代理并将单次超时设为 30 秒即可（重试带同一个 `Idempotency-Key` 不重复扣费）。在线充值 $10 起，支持微信支付和支付宝。

## 其他 AI 客户端接入

- [Claude Code](https://feedmcp.com/zh/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（Streamable HTTP）
- [Claude（Desktop / Web）](https://feedmcp.com/zh/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP 服务器（Streamable HTTP）
- [Cursor](https://feedmcp.com/zh/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.cursor/mcp.json`）
- [OpenAI Codex CLI](https://feedmcp.com/zh/integrations/codex/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`~/.codex/config.toml`）
- [Windsurf](https://feedmcp.com/zh/integrations/windsurf/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`mcp_config.json`）
- [Google Antigravity](https://feedmcp.com/zh/integrations/antigravity/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（`mcp_config.json` 或 `agy mcp add`）
- [Cherry Studio](https://feedmcp.com/zh/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：可视化远程 MCP（可流式传输的 HTTP）
- [ChatGPT（连接器 / Custom GPT Actions）](https://feedmcp.com/zh/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP 连接器（OAuth 登录），或 OpenAPI Actions 导入（`/openapi.json`）
- [WorkBuddy](https://feedmcp.com/zh/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或 `agents.md` 自动配置
- [豆包工作](https://feedmcp.com/zh/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：复制一段话发给豆包工作，或添加自定义连接器（HTTP / OAuth）
- [扣子（Coze，现 TRAE 轻量版）](https://feedmcp.com/zh/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：MCP 插件（资源库），或环境变量 + REST API（TRAE 编程轻量版）
- [通义千问（Qwen / 百炼 / 千问办公）](https://feedmcp.com/zh/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或百炼自定义 HTTP 工具
- [Dify 与 n8n 自动化工作流](https://feedmcp.com/zh/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：Dify 插件（Marketplace 安装）/ OpenAPI 导入 / HTTP Request 节点 / MCP 节点
- [Postman / Apifox](https://feedmcp.com/zh/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：URL 导入 OpenAPI 3.1（`/openapi.json`）
- [国产 AI 客户端兼容清单](https://feedmcp.com/zh/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：Trae、CodeBuddy、千问办公、Dify、通义灵码等的配置对照

---

网页版: https://feedmcp.com/zh/integrations/deepseek/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations
