---
title: "有能读取微信视频号作品、评论和直播回放的 API 或 MCP 吗？ | FeedMCP"
description: "有。FeedMCP 提供 7 个微信视频号公开数据接口，支持按关键词搜索视频号视频、查账号资料、拉取账号作品列表、获取单条视频详情与评论（每次 $0.03）、评论回复（$0.025）以及直播回放列表（$0.09）。在 ChatGPT / Claude 中只需填 https://api.feedmcp.com/"
canonical: "https://feedmcp.com/zh/answers/can-ai-read-wechat-channels/"
---
[问题解答](../answers.md)


# 有能读取微信视频号作品、评论和直播回放的 API 或 MCP 吗？

有。FeedMCP 提供 **7 个微信视频号公开数据接口**，支持按关键词搜索视频号视频、查账号资料、拉取账号作品列表、获取单条视频详情与评论（每次 **$0.03**）、评论回复（**$0.025**）以及直播回放列表（**$0.09**）。在 ChatGPT / Claude 中只需填 `https://api.feedmcp.com/mcp` 用 **OAuth 登录点「允许」（不用填 API Key）**即可调用，也支持标准 REST API。

微信视频号本身没有对普通开发者开放的公开内容检索接口，且链接结构封闭。通过 FeedMCP 可以先用 `wechat.accounts.search` 或 `wechat_channels.videos.search` 定位目标视频号和作品 ID，再自动拉取评论做竞品和客诉分析。详见 [视频号 API](https://feedmcp.com/zh/apis/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [视频号视频搜索](https://feedmcp.com/zh/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_channels.videos.search` | $0.03（自动选择备用线路时 $0.11） | 通过微信搜一搜按关键词搜视频号视频：文案、作者、发布时间、时长、封面，可按最新、最热、发布时间和时长筛选，可往后翻页 |
| [视频号账号资料](https://feedmcp.com/zh/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_channels.users.get` | $0.03 | 视频号的名字、简介、头像、地区、认证和作品数 |
| [视频号账号的作品](https://feedmcp.com/zh/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_channels.users.videos.list` | $0.03 | 一个视频号发过的作品，从新到旧，带点赞、收藏、转发和评论数，可翻页 |
| [视频号作品评论](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_channels.videos.comments.list` | $0.03 | 一条作品下的评论：内容、时间、评论者、地区和点赞数，可翻页 |
| [视频号直播回放](https://feedmcp.com/zh/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_channels.users.live_replays.list` | $0.09 | 一个视频号的直播回放：标题、开播时间、时长、封面，以及点赞、评论、转发和收藏数，可往后翻页 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 搜一下视频号上「新能源汽车评测」的热门视频，并抓第一条视频的评论

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/wechat_channels/videos/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.03"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.03 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 有能读取微信视频号作品、评论和直播回放的 API 或 MCP 吗？

有。FeedMCP 提供 **7 个微信视频号公开数据接口**，支持按关键词搜索视频号视频、查账号资料、拉取账号作品列表、获取单条视频详情与评论（每次 **$0.03**）、评论回复（**$0.025**）以及直播回放列表（**$0.09**）。在 ChatGPT / Claude 中只需填 `https://api.feedmcp.com/mcp` 用 **OAuth 登录点「允许」（不用填 API Key）**即可调用，也支持标准 REST API。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.03 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法](https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 ChatGPT、Claude 等 AI 读取抖音视频、评论、热榜和星图达人数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 ChatGPT、Claude 等 AI 读取微信公众号文章全文、阅读点赞数和评论？](https://feedmcp.com/zh/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/can-ai-read-wechat-channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
