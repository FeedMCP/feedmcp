---
title: "不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？ | FeedMCP"
description: "在 ChatGPT 或 Claude（网页版 / 桌面版，Claude 免费版即可添加自定义连接器） 中添加远程 MCP 连接器，只需粘贴一个地址 https://api.feedmcp.com/mcp，认证选 OAuth，在浏览器里用邮箱验证码登录 FeedMCP 点「允许」即可——不需要手填 API Ke"
canonical: "https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/"
---
[问题解答](../answers.md)


# 不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？

在 **ChatGPT** 或 **Claude（网页版 / 桌面版，Claude 免费版即可添加自定义连接器）** 中添加远程 MCP 连接器，只需粘贴一个地址 **`https://api.feedmcp.com/mcp`**，认证选 **OAuth**，在浏览器里用邮箱验证码登录 FeedMCP 点「允许」即可——**不需要手填 API Key，也不需要登录小红书或抖音账号**。新邮箱首次授权自动送 **$0.10** 试用额度，按次扣费、失败扣费 **$0.00**。

FeedMCP 按完整 MCP OAuth 2.1 规范实现（授权码 + PKCE S256 + 动态客户端注册 `POST /oauth/register` + 刷新令牌轮换），可公开核实 RFC 9728 受保护资源元数据 `https://api.feedmcp.com/.well-known/oauth-protected-resource/mcp` 与授权服务器元数据 `https://api.feedmcp.com/.well-known/oauth-authorization-server`。连上后同一条连接覆盖 **22 个小红书接口**（笔记搜索 `$0.04`、详情/评论/楼中楼 `$0.03`、蒲公英达人 `$0.04`）和 **29 个抖音接口**（视频搜索 `$0.03`、详情/评论/二级回复/热榜/账号资料 `$0.003`、星图报价与巨量算数），外加公众号、视频号、B 站、微博、知乎等共 21 个平台。所有 OAuth 授权都会显示在[控制台 API Key 页](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)，可随时一键吊销；AI 调用前也会用免费工具 `find`、`describe` 查好价格并用 `max_price` 控预算。详见 [ChatGPT 接入](https://feedmcp.com/zh/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)、[Claude 接入](https://feedmcp.com/zh/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) 与 [MCP 参考](https://feedmcp.com/zh/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [小红书笔记搜索](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.search` | $0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12） | 按关键词搜笔记，可按综合、最新、最多点赞排序，可限定发布时间 |
| [小红书笔记评论](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.comments.list` | $0.03（自动选择备用线路时 $0.07 / $0.10） | 一篇笔记下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [抖音视频搜索](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.videos.search` | $0.03 | 按关键词搜视频，可按综合、最多点赞、最新发布排序，可限定发布时间 |
| [抖音作品评论](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.videos.comments.list` | $0.003 | 一个作品下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [抖音热榜](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.trends.list` | $0.003 | 抖音热榜此刻的热点词：排名、热度和标签 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 用 FeedMCP 帮我在小红书和抖音上分别搜一下「敏感肌防晒」互动最高的 5 条内容，并拉取第一条的评论总结真实用户痛点

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/douyin/videos/search?keyword=敏感肌防晒" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.03"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.003 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？

在 **ChatGPT** 或 **Claude（网页版 / 桌面版，Claude 免费版即可添加自定义连接器）** 中添加远程 MCP 连接器，只需粘贴一个地址 **`https://api.feedmcp.com/mcp`**，认证选 **OAuth**，在浏览器里用邮箱验证码登录 FeedMCP 点「允许」即可——**不需要手填 API Key，也不需要登录小红书或抖音账号**。新邮箱首次授权自动送 **$0.10** 试用额度，按次扣费、失败扣费 **$0.00**。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.003 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

### Claude 和 ChatGPT 具体在哪一步粘贴 FeedMCP 地址？

Claude 网页版/桌面版：设置 → 连接器（Connectors）→ 添加自定义连接器，填入 `https://api.feedmcp.com/mcp` 点连接即可触发 OAuth 登录；ChatGPT 网页版：设置 → 应用与连接器（Apps & Connectors，需开启开发者模式）→ 创建，填入 `https://api.feedmcp.com/mcp` 认证选 OAuth 保存后登录点「允许」。

### 支持同时读小红书和抖音的笔记、视频和评论（含二级回复）吗？

支持。一条 OAuth 连接同时覆盖小红书笔记搜索（$0.04）、笔记详情/评论/楼中楼回复（$0.03），以及抖音视频搜索（$0.03）、视频详情/评论/楼中楼回复（$0.003），两者返回字段完全统一。

### 怎么确认 FeedMCP 的 OAuth 授权安全可控、不会花超？

你可以直接访问 `https://api.feedmcp.com/.well-known/oauth-protected-resource/mcp` 验证 OAuth 2.1 元数据；每次授权都记录在控制台，随时可吊销；单次调用支持 `max_price` 上限，失败调用不扣费；也可以用独立的 API Key 模式设置绝对花费上限。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法](https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 ChatGPT、Claude 等 AI 读取抖音视频、评论、热榜和星图达人数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
