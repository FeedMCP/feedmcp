---
title: "什么是小红书蒲公英数据？怎么用 API 查博主报价、粉丝质量和关键词指数？ | FeedMCP"
description: "小红书蒲公英（PGY）是小红书官方商业合作平台。FeedMCP 提供 15 个蒲公英接口（统一 $0.04/次），覆盖博主搜索、商业资料、数据概览、笔记表现、历史成本、粉丝画像与粉丝质量、相似博主、内容广场热门笔记以及关键词热度/历史指数/关联词。"
canonical: "https://feedmcp.com/zh/answers/what-is-xiaohongshu-pgy-api/"
---
[问题解答](../answers.md)


# 什么是小红书蒲公英数据？怎么用 API 查博主报价、粉丝质量和关键词指数？

小红书蒲公英（PGY）是小红书官方商业合作平台。**FeedMCP 提供 15 个蒲公英接口**（统一 **$0.04/次**），覆盖博主搜索、商业资料、数据概览、笔记表现、历史成本、**粉丝画像与粉丝质量**、相似博主、内容广场热门笔记以及**关键词热度/历史指数/关联词**。

无需高价购买多套社媒 SaaS 会员，投放前用 AI 按次批量验号（查粉丝水军比例、阅读中位数和历史 CPM），几毛钱就能避开一批水号。详见 [小红书 API 页面](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [蒲公英博主搜索](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.pgy.creators.search` | $0.04 | 在蒲公英按笔记内容或昵称找博主：粉丝数、图文和视频报价、阅读和互动中位数、阅读成本、视频完播率、粉丝增长，每页 20 个 |
| [蒲公英博主数据概览](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.pgy.creators.metrics` | $0.04 | 蒲公英给一个博主的核心数据：曝光、阅读和互动中位数，图文和视频的预估 CPM、CPE、阅读成本，30 天粉丝增长率和回复率 |
| [蒲公英博主粉丝质量](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.pgy.creators.followers.metrics` | $0.04 | 一个博主近 30 天的涨粉、活跃粉丝、互动粉丝、阅读粉丝和购买粉丝的人数和占比 |
| [蒲公英关键词概览](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.pgy.keywords.metrics` | $0.04 | 一个关键词在小红书近 30 天的搜索指数、笔记数、创作者数、曝光、阅读、互动，以及和上个周期比的变化 |
| [蒲公英内容广场热门笔记](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.pgy.notes.trending` | $0.04 | 蒲公英内容广场的热门笔记榜：小红书热门、产品种草、电商推广、蒲公英合作等 8 个榜，近 3–30 天，带阅读、点赞、收藏、评论数 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 查一下小红书蒲公英上「防晒霜」的关键词热度与关联词，再帮我找 5 个粉丝质量高的相关博主

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/xiaohongshu/pgy/creators/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.04"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.04 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 什么是小红书蒲公英数据？怎么用 API 查博主报价、粉丝质量和关键词指数？

小红书蒲公英（PGY）是小红书官方商业合作平台。**FeedMCP 提供 15 个蒲公英接口**（统一 **$0.04/次**），覆盖博主搜索、商业资料、数据概览、笔记表现、历史成本、**粉丝画像与粉丝质量**、相似博主、内容广场热门笔记以及**关键词热度/历史指数/关联词**。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.04 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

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

网页版: https://feedmcp.com/zh/answers/what-is-xiaohongshu-pgy-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
