---
title: "怎么通过 API 获取抖音巨量算数（Ocean Engine）关键词指数和人群画像？ | FeedMCP"
description: "FeedMCP 提供 8 个巨量算数指数接口：关键词每日指数（$0.006/次），关联词、关键词人群画像（含 TGI）、实时热点、高指数视频以及达人核心指标/粉丝画像/热门视频全部仅 $0.002/次，支持按次调用和 MCP 直接问答。"
canonical: "https://feedmcp.com/zh/answers/ocean-engine-douyin-index-api/"
---
[问题解答](../answers.md)


# 怎么通过 API 获取抖音巨量算数（Ocean Engine）关键词指数和人群画像？

FeedMCP 提供 **8 个巨量算数指数接口**：关键词每日指数（**$0.006/次**），关联词、关键词人群画像（含 TGI）、实时热点、高指数视频以及达人核心指标/粉丝画像/热门视频全部仅 **$0.002/次**，支持按次调用和 MCP 直接问答。

可用于电商选品趋势判断、季节性需求预测和人群 TGI 定位，返回已标准化的时间序列和分布对象，AI 可直接画图分析。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [巨量算数关键词指数](https://feedmcp.com/zh/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.index.keywords.history` | $0.006 | 1–5 个关键词在抖音每天的综合指数和搜索指数，默认最近 30 天，可限定省份。只有巨量算数收录的词才有数据，搜索量很小的长尾词查不到 |
| [巨量算数关联词](https://feedmcp.com/zh/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.index.keywords.related` | $0.002 | 和一个关键词关联最强的词（按周算）：关联度排名、搜索指数和关联度变化。只有巨量算数收录的词才有数据，搜索量很小的长尾词查不到 |
| [巨量算数关键词人群画像](https://feedmcp.com/zh/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.index.keywords.audience.get` | $0.002 | 在抖音搜和看这个关键词的人：年龄、性别、省份、城市、城市等级和兴趣分布，每项带占比和 TGI |
| [巨量算数实时热点](https://feedmcp.com/zh/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.index.trends.list` | $0.002 | 巨量算数的实时热点榜或上升最快的热点榜，约 30 条：热点、热度指数和分类 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 查一下巨量算数里「冲锋衣」最近 30 天的关键词趋势、关联词和人群性别年龄 TGI

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/douyin/index/keywords/history" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.006"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.002 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 怎么通过 API 获取抖音巨量算数（Ocean Engine）关键词指数和人群画像？

FeedMCP 提供 **8 个巨量算数指数接口**：关键词每日指数（**$0.006/次**），关联词、关键词人群画像（含 TGI）、实时热点、高指数视频以及达人核心指标/粉丝画像/热门视频全部仅 **$0.002/次**，支持按次调用和 MCP 直接问答。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.002 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 ChatGPT、Claude 等 AI 读取抖音视频、评论、热榜和星图达人数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么低成本导出抖音视频评论区数据做用户反馈分析？](https://feedmcp.com/zh/answers/export-douyin-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/ocean-engine-douyin-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
