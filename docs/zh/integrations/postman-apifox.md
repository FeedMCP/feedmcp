---
title: "Postman / Apifox 导入 OpenAPI：调试小红书、抖音、公众号数据接口 | FeedMCP"
description: "FeedMCP 的 311 个数据接口都写在一份公开的 OpenAPI 3.1 文件里（`https://feedmcp.com/openapi.json`）。在 Postman 或 Apifox 里用 URL 导入它，就能看到每个接口的参数和返回字段，填一次 Bearer Key 就能调试小红书、抖音、公众"
canonical: "https://feedmcp.com/zh/integrations/postman-apifox/"
---
[客户端接入](../integrations.md) / Postman / Apifox


# Postman / Apifox 导入 OpenAPI：调试小红书、抖音、公众号数据接口

FeedMCP 的 311 个数据接口都写在一份公开的 OpenAPI 3.1 文件里（`https://feedmcp.com/openapi.json`）。在 Postman 或 Apifox 里用 URL 导入它，就能看到每个接口的参数和返回字段，填一次 Bearer Key 就能调试小红书、抖音、公众号、TikTok、YouTube 等平台的接口，调通后再生成 Python、Node.js 或 curl 代码。

| 项目 | 说明 |
| --- | --- |
| 支持方式 | URL 导入 OpenAPI 3.1（`/openapi.json`） |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| 覆盖范围 | 45 个平台 · 311 个接口 |
| 计费 | 按次付费（$0.0005 起），失败不收费，注册送 $0.10（$10 起充，支持微信支付和支付宝） |

## 接入步骤

### 1. 拿一把带花费上限的 API Key

前往 [控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) 用邮箱注册（送 $0.10 试用额度，不用绑卡），新建一把专门给 Postman / Apifox 使用的 API Key（`fmk_live_…`）并设置花费上限。

### 2. 在 Postman / Apifox 中填入 FeedMCP 配置

### Postman

1. 点左上角 **Import**，粘贴 `https://feedmcp.com/openapi.json`，导入为 **Postman Collection**。
2. 打开导入的集合，在 **Authorization** 标签里把 Auth Type 设为 **Bearer Token**，Token 填 `{{feedmcp_key}}`；再到 **Environments** 新建变量 `feedmcp_key`，值填你的 Key，并选中这个环境。
3. 集合里的请求保持 **Inherit auth from parent**，就都会带上这个 Key。请求地址应以 `https://api.feedmcp.com` 开头（取自 OpenAPI 文件里的 `servers`）。

### Apifox

1. 在团队项目里点 **导入项目**，或在已有项目里进入 **项目设置 → 导入数据**，格式选 OpenAPI/Swagger，用 **URL 导入**，填 `https://feedmcp.com/openapi.json`。
2. 导入选项里打开 **导入 Servers 为环境**（得到 `https://api.feedmcp.com` 环境）和 **导入 Security Scheme**。
3. 在项目根目录的 **Auth** 里选 **Bearer Token**，填你的 Key；接口继承父级目录的 Auth。

### 3. 验证连通性

先新建一个请求 `GET https://api.feedmcp.com/v1/catalog/search?q=抖音热榜`，不用 Key、不扣费，能返回接口列表说明网络通。再在集合里打开 Douyin trending list（`GET /v1/douyin/trends/list`）点 Send，返回 `code: "ok"` 并带 `meta.billing`，就说明 Key 和扣费都正常，这次花 $0.003。

## 导入后先试这几个请求

| 请求 | 单价 |
| --- | --- |
| `GET /v1/catalog/search?q=小红书评论`（查接口，不在导入的集合里） | 免费，不用 Key |
| `GET /v1/douyin/trends/list`（抖音热榜） | $0.003 |
| `GET /v1/xiaohongshu/notes/search?keyword=露营`（小红书笔记搜索） | $0.04 |
| `GET /v1/wechat_mp/articles/get?url=文章链接`（公众号文章正文） | $0.03 |

## 注意事项

- 导入后接口按平台分组。只用某几个平台的话，删掉不用的文件夹就行。
- 接口会持续增加。Apifox 可以在 **项目设置 → 导入数据 → 定时导入** 里把这个 URL 设成数据源自动同步；Postman 重新导入同一个 URL 即可更新。
- 用 Collection Runner 或自动化测试批量跑之前，在集合上加请求头 `X-Max-Price`（比如 `0.05`）：单价高于它的请求会直接被拒，不扣费。
- 调通后，Postman 点请求右侧的 **</>**（Code），Apifox 用 **生成代码**，就能拿到 Python、Node.js、curl 等语言的调用代码。

## 常见问题

### Postman / Apifox 接 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0005 起（大多数平台 $0.003/次，小红书和微信 $0.03/次），失败调用不收费。注册送 $0.10 试用额度。

### 怎么防止 Postman / Apifox 自动调用把余额花超？

在控制台给这把 Key 设总花费上限，花到上限后自动停止；同时在请求或 MCP 调用中传 `X-Max-Price` / `max_price` 限制单次上限。

### 在 Postman / Apifox 里能读哪些平台的数据？

全部 45 个平台、311 个接口：TikTok、YouTube、Instagram、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Meta 广告库、Google 广告透明中心、小红书、抖音、快手、微信公众号、视频号、微信搜一搜、微博、知乎、B 站、京东、淘宝、1688、拼多多、闲鱼、得物、亚马逊、eBay、Etsy、Temu、Shopee、速卖通、沃尔玛、阿里国际站、Google 购物、Shopify、Google 搜索、Google 趋势、Similarweb、Ahrefs、Semrush、SEO 关键词和外链、网页检测、AI 回答。见[全部接口](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)。

### 导入后有多少个请求？

全部 311 个数据接口，都是 GET 请求。免费的查接口、价格和状态接口（`/v1/catalog/search`、`/v1/catalog/prices`、`/v1/catalog/status`）不在文件里，需要时自己新建请求。

## 其他 AI 客户端接入

- [Claude Code](https://feedmcp.com/zh/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：原生远程 MCP（Streamable HTTP）
- [Claude（Desktop / Web）](https://feedmcp.com/zh/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP 服务器（Streamable HTTP）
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
- [国产 AI 客户端兼容清单](https://feedmcp.com/zh/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：Trae、CodeBuddy、千问办公、Dify、通义灵码等的配置对照

---

网页版: https://feedmcp.com/zh/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations
