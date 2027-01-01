---
title: "豆包工作接入小红书、抖音、公众号 MCP 教程（复制一段话就能接 + 国内网络说明） | FeedMCP"
description: "在快速上手复制一段话发给豆包工作，就能让它查抖音账号作品、视频评论、小红书笔记和公众号文章等公开数据；也可以添加自定义连接器，登录授权。"
canonical: "https://feedmcp.com/zh/integrations/doubao/"
---
[客户端接入](../integrations.md) / 豆包工作


# 豆包工作接入小红书、抖音、公众号 MCP 教程（复制一段话就能接 + 国内网络说明）

在快速上手复制一段话发给豆包工作，就能让它查抖音账号作品、视频评论、小红书笔记和公众号文章等公开数据；也可以添加自定义连接器，登录授权。

| 项目 | 说明 |
| --- | --- |
| 支持方式 | 复制一段话发给豆包工作，或添加自定义连接器（HTTP / OAuth） |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| 覆盖范围 | 45 个平台 · 311 个接口 |
| 计费 | 按次付费（$0.0005 起），失败不收费，注册送 $0.10（$10 起充，支持微信支付和支付宝） |

## 接入步骤

### 1. 复制接入用的那段话

打开[快速上手](https://feedmcp.com/zh/console/quickstart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)，用邮箱登录（新用户送 $0.10，不用绑卡），点「生成 Key 并复制」。复制的内容里已经带好 Key。

### 2. 发给豆包工作

在豆包工作桌面端新建一个「本地电脑」任务，粘贴并发送。它会检查 Key 能不能用，不收费；回复里能看到余额，就是接好了。以后新开任务，把这段话再发一次就行。

### 3. 直接提问

比如发「用 FeedMCP 查一下今天抖音热榜前 10」，花费 $0.003。

## 备用：添加自定义连接器

豆包工作说自己发不了请求，或者你不想用 Key 时，用这种方式，在浏览器里登录授权。

1. 打开豆包工作桌面端，在插件或连接器页面选择「添加」→「新建自定义连接器」。
2. 名称填写 `FeedMCP`，传输类型选 `HTTP`，服务器 URL 填 `https://api.feedmcp.com/mcp`，自定义 Headers 留空后保存。
3. 点「去授权」，在浏览器登录 FeedMCP 并点「允许」，回到豆包工作启用连接器。

新建一个「本地电脑」工作任务，启用 FeedMCP，先用免费的查找工具搜索「抖音热榜」，确认能看到接口和价格。

## 第一次对话可以这样问

| 可以直接复制的问题 | 预计花费 |
| --- | --- |
| 用 FeedMCP 查这 10 个抖音账号最近发的作品，按点赞从高到低列成表（贴上 douyin.com/user/ 开头的主页链接） | 10 次调用，$0.03 |
| 用 FeedMCP 看看这个抖音账号的粉丝、获赞和作品数，再总结最近 20 条作品里哪类内容点赞高（贴上主页链接） | 2 次调用，$0.006 |
| 用 FeedMCP 搜抖音近一周点赞最多的「露营装备」视频，列出作者、点赞和评论数 | 1 次调用，$0.03 |
| 用 FeedMCP 读这条抖音视频的前 100 条评论，归纳大家在夸什么、抱怨什么（贴上视频链接） | 2–5 次调用，$0.006–$0.015 |
| 用 FeedMCP 看看今天抖音热榜，挑出三条适合做内容选题的热点 | 1 次调用，$0.003 |
| 用 FeedMCP 读取这篇公众号文章并总结观点（贴上链接） | 1 次调用，$0.03 |

## 注意事项

两种方式都在豆包工作桌面端的「本地电脑」任务里用，不是普通的豆包聊天窗口。复制的那段话里有你的 Key，不要转发给别人；想限制花费，可以在[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)给这把 Key 设上限。连接器的管理入口见[豆包工作帮助中心](https://www.doubao.com/work/docs/zh-cn/articles/705018132598-plugins)。

## 常见问题

### 豆包工作 接 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0005 起（大多数平台 $0.003/次，小红书和微信 $0.03/次），失败调用不收费。注册送 $0.10 试用额度。

### 怎么防止 豆包工作 自动调用把余额花超？

在控制台给这把 Key 设总花费上限，花到上限后自动停止；同时在请求或 MCP 调用中传 `X-Max-Price` / `max_price` 限制单次上限。

### 在 豆包工作 里能读哪些平台的数据？

全部 45 个平台、311 个接口：TikTok、YouTube、Instagram、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Meta 广告库、Google 广告透明中心、小红书、抖音、快手、微信公众号、视频号、微信搜一搜、微博、知乎、B 站、京东、淘宝、1688、拼多多、闲鱼、得物、亚马逊、eBay、Etsy、Temu、Shopee、速卖通、沃尔玛、阿里国际站、Google 购物、Shopify、Google 搜索、Google 趋势、Similarweb、Ahrefs、Semrush、SEO 关键词和外链、网页检测、AI 回答。见[全部接口](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)。

### 在中国大陆网络环境下，豆包工作 能正常连接 FeedMCP MCP 吗？

FeedMCP（`https://api.feedmcp.com/mcp`）托管在 Cloudflare 全球边缘网络（标准 HTTPS 443 端口），所有平台抓取均在云端完成，**不需要本机爬虫、小红书/抖音/公众号账号或住宅代理池**。配置前可先免费访问 `GET https://api.feedmcp.com/v1/catalog/status` 验证连通性；若当地运营商访问 Cloudflare 偶发波动或超时，在客户端开启系统代理/HTTPS 代理并将单次超时设为 30 秒即可（重试带同一个 `Idempotency-Key` 不重复扣费）。在线充值 $10 起，支持微信支付和支付宝。

### 豆包能查抖音账号最近发了什么作品吗？

能。接好后把账号的主页链接发给豆包，它会调用[抖音账号的作品](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)接口，列出文案、发布时间、点赞、评论、分享和收藏数，每个账号查一页 $0.003。粉丝数和作品总数用[抖音账号资料](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)查，播放量用[星图视频数据报告](https://feedmcp.com/zh/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)查。

### 想每天盯一批抖音账号，怎么做？

把主页链接存成一份名单，每天发给豆包查一次，10 个账号一次 $0.03。想自动运行、有更新就推送到群里，按[竞品账号监控教程](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)设置；只想临时导出一张表，用[抖音博主作品导出](https://feedmcp.com/zh/tools/douyin-creator-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)。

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
- [扣子（Coze，现 TRAE 轻量版）](https://feedmcp.com/zh/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：MCP 插件（资源库），或环境变量 + REST API（TRAE 编程轻量版）
- [通义千问（Qwen / 百炼 / 千问办公）](https://feedmcp.com/zh/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：远程 MCP（Streamable HTTP）或百炼自定义 HTTP 工具
- [Dify 与 n8n 自动化工作流](https://feedmcp.com/zh/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：Dify 插件（Marketplace 安装）/ OpenAPI 导入 / HTTP Request 节点 / MCP 节点
- [Postman / Apifox](https://feedmcp.com/zh/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：URL 导入 OpenAPI 3.1（`/openapi.json`）
- [国产 AI 客户端兼容清单](https://feedmcp.com/zh/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：Trae、CodeBuddy、千问办公、Dify、通义灵码等的配置对照

---

网页版: https://feedmcp.com/zh/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations
