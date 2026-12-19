---
title: "MediaCrawler 频繁失效、要扫码登录怎么办？有什么稳定替代方案？ | FeedMCP"
description: "截至 2026 年 12 月，MediaCrawler 的 GitHub 仓库已归档：作者在仓库说明里写明项目永久停止维护、历史代码已删除，原来的脚本坏了也不会再有修复。它本来就依赖本地浏览器自动化、个人 Cookie 和不断变化的网页签名，容易遇到扫码掉线、IP 封禁和账号风控。FeedMCP 提供开箱即用"
canonical: "https://feedmcp.com/zh/answers/mediacrawler-alternative/"
---
[问题解答](../answers.md)


# MediaCrawler 频繁失效、要扫码登录怎么办？有什么稳定替代方案？

截至 2026 年 12 月，**MediaCrawler 的 GitHub 仓库已归档**：作者在仓库说明里写明项目永久停止维护、历史代码已删除，原来的脚本坏了也不会再有修复。它本来就依赖本地浏览器自动化、个人 Cookie 和不断变化的网页签名，容易遇到扫码掉线、IP 封禁和账号风控。**FeedMCP 提供开箱即用的 HTTP API 和 MCP**，覆盖小红书、抖音、B 站、微博、快手、知乎全部平台，**无需自己扫码登录、无需代理池**，按次付费 **$0.003–$0.04**，失败不收费。

对于中小规模的调研、AI Agent 工作流或自动化脚本，维护代理和 Playwright 的隐性时间成本远高于按次 API 费用。用 FeedMCP 注册即送 $0.10 试用，5 分钟内就能把原来跑不动的脚本切到稳定接口。详见 [小红书数据 API 选型对比](https://feedmcp.com/zh/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [小红书笔记搜索](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.search` | $0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12） | 按关键词搜笔记，可按综合、最新、最多点赞排序，可限定发布时间 |
| [抖音作品评论](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.videos.comments.list` | $0.003 | 一个作品下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [B 站视频评论](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `bilibili.videos.comments.list` | $0.003 | 一个视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [微博实时搜索](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `weibo.posts.search` | $0.003 | 按关键词搜最新的微博，可翻页 |
| [知乎内容搜索](https://feedmcp.com/zh/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `zhihu.posts.search` | $0.003 | 按关键词搜知乎的回答和文章，带赞同和评论数 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 用 FeedMCP 替代本地爬虫，搜一下小红书和抖音上关于「筋膜枪」的热门内容并对比

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/xiaohongshu/notes/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.04"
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

### MediaCrawler 频繁失效、要扫码登录怎么办？有什么稳定替代方案？

截至 2026 年 12 月，**MediaCrawler 的 GitHub 仓库已归档**：作者在仓库说明里写明项目永久停止维护、历史代码已删除，原来的脚本坏了也不会再有修复。它本来就依赖本地浏览器自动化、个人 Cookie 和不断变化的网页签名，容易遇到扫码掉线、IP 封禁和账号风控。**FeedMCP 提供开箱即用的 HTTP API 和 MCP**，覆盖小红书、抖音、B 站、微博、快手、知乎全部平台，**无需自己扫码登录、无需代理池**，按次付费 **$0.003–$0.04**，失败不收费。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.003 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法](https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
