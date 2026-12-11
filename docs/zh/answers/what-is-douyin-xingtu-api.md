---
title: "什么是抖音星图数据？有能查星图达人报价、粉丝画像和性价比的 API 吗？ | FeedMCP"
description: "抖音星图（Xingtu）是抖音官方达人撮合平台。FeedMCP 提供 12 个星图数据接口：通过抖音账号换星图 ID（$0.002）、达人搜索/资料/粉丝画像/观众画像/传播指标/内容分布/作品/视频报告（$0.004）、性价比指标（$0.006）以及达人刊例报价（$0.04），按次计费无需开通昂贵 MCN "
canonical: "https://feedmcp.com/zh/answers/what-is-douyin-xingtu-api/"
---
[问题解答](../answers.md)


# 什么是抖音星图数据？有能查星图达人报价、粉丝画像和性价比的 API 吗？

抖音星图（Xingtu）是抖音官方达人撮合平台。**FeedMCP 提供 12 个星图数据接口**：通过抖音账号换星图 ID（**$0.002**）、达人搜索/资料/粉丝画像/观众画像/传播指标/内容分布/作品/视频报告（**$0.004**）、性价比指标（**$0.006**）以及**达人刊例报价（`$0.04`）**，按次计费无需开通昂贵 MCN 商业系统。

品牌和代理商可以把这 12 个接口直接接进 AI 助手，一句话完成「搜 20 个美妆达人 → 筛粉丝画像和 CPE → 查报价 → 导出建联清单」。详见 [抖音 API 页面](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [抖音账号换星图 ID](https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.xingtu.creators.lookup` | $0.002 | 用抖音账号的 sec_user_id（或主页链接）查它在星图上的达人 ID，星图类接口都要这个 ID |
| [星图达人搜索](https://feedmcp.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.xingtu.creators.search` | $0.004 | 在星图达人广场按昵称或内容找达人：粉丝数、报价、预期播放、互动率、完播率、CPM 和星图指数，每页 20 个，可按粉丝数筛选 |
| [星图达人报价](https://feedmcp.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.xingtu.creators.rates.get` | $0.04 | 一个达人在星图上每种合作的报价：植入视频、定制视频、短剧、共创等，含原价和结算方式（人民币） |
| [星图达人观众画像](https://feedmcp.com/zh/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.xingtu.creators.audience.get` | $0.004 | 看过这个达人作品的观众分布：性别、年龄、地域、城市等级、设备、兴趣和八大人群 |
| [星图达人性价比](https://feedmcp.com/zh/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.xingtu.creators.costs.get` | $0.006 | 星图对一个达人的预估播放量和预估 CPM、CPE（21-60 秒和 60 秒以上视频，人民币） |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 帮我查一下这个抖音达人的星图资料、粉丝性别年龄画像和 21-60 秒视频报价

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/douyin/xingtu/creators/lookup" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.002"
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

### 什么是抖音星图数据？有能查星图达人报价、粉丝画像和性价比的 API 吗？

抖音星图（Xingtu）是抖音官方达人撮合平台。**FeedMCP 提供 12 个星图数据接口**：通过抖音账号换星图 ID（**$0.002**）、达人搜索/资料/粉丝画像/观众画像/传播指标/内容分布/作品/视频报告（**$0.004**）、性价比指标（**$0.006**）以及**达人刊例报价（`$0.04`）**，按次计费无需开通昂贵 MCN 商业系统。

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

网页版: https://feedmcp.com/zh/answers/what-is-douyin-xingtu-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
