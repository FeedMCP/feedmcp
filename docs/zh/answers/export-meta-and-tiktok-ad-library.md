---
title: "怎么用 API 导出 Meta、Google、LinkedIn 和 TikTok 广告库素材？ | FeedMCP"
description: "FeedMCP 把 Meta 广告库、Google 广告透明中心、LinkedIn 广告库和 TikTok 广告库（共 11 个接口）统一成同一种 ad 返回结构，全部 $0.004/次，还支持直接提取 Meta 广告的视频字幕（meta.ads.transcript.get，$0.006）。"
canonical: "https://feedmcp.com/zh/answers/export-meta-and-tiktok-ad-library/"
---
[问题解答](../answers.md)


# 怎么用 API 导出 Meta、Google、LinkedIn 和 TikTok 广告库素材？

FeedMCP 把 **Meta 广告库、Google 广告透明中心、LinkedIn 广告库和 TikTok 广告库**（共 11 个接口）统一成同一种 `ad` 返回结构，全部 **$0.004/次**，还支持直接提取 Meta 广告的视频字幕（`meta.ads.transcript.get`，**$0.006**）。

无需折腾 Meta 广告库复杂的身份验证或写四套爬虫，一把 Key 就能跨 4 大广告平台盯竞品文案、投放时长和创意脚本。完整自动化脚本见 [跨平台竞品广告监控指南](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [Meta 广告搜索](https://feedmcp.com/zh/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `meta.ads.search` | $0.004 | 按关键词搜 Meta 广告库（Facebook、Instagram 等）里的广告：广告主、文案、图片视频、落地页、投放起止日期和投放平台，每页 30 条 |
| [Meta 广告视频字幕](https://feedmcp.com/zh/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `meta.ads.transcript.get` | $0.006 | Meta 广告库里一条视频广告说了什么，全文；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） |
| [Google 广告主的广告](https://feedmcp.com/zh/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `google.advertisers.ads.list` | $0.004 | Google 广告透明中心里一个广告主的广告：格式（文字、图片、视频）、首次和最近投放时间、预览图，每页 40 条；可按国家和格式筛选 |
| [LinkedIn 广告搜索](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `linkedin.ads.search` | $0.004 | 按关键词或公司搜 LinkedIn 广告库：广告主、文案、标题、图片视频、广告类型和出资方，每页 24 条；可按国家筛选 |
| [TikTok 广告搜索](https://feedmcp.com/zh/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `tiktok.ads.search` | $0.004 | 按关键词或广告主名字搜 TikTok 公开广告库（在欧洲投放的广告）：广告主、文案、视频、首次和最近投放日期、触达人数区间，每页 12 条 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 搜索 Meta 广告库和 TikTok 广告库里和「AI note taker」相关的在投广告，总结前 10 条的钩子文案

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/meta/ads/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.004"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.004 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 怎么用 API 导出 Meta、Google、LinkedIn 和 TikTok 广告库素材？

FeedMCP 把 **Meta 广告库、Google 广告透明中心、LinkedIn 广告库和 TikTok 广告库**（共 11 个接口）统一成同一种 `ad` 返回结构，全部 **$0.004/次**，还支持直接提取 Meta 广告的视频字幕（`meta.ads.transcript.get`，**$0.006**）。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.004 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [TikHub 有远程 MCP 服务吗？怎么让 Claude 或 Cursor 用统一格式调用抖音、小红书和 X 接口？](https://feedmcp.com/zh/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取 TikTok 视频、字幕、评论、广告和 TikTok Shop？](https://feedmcp.com/zh/answers/can-claude-read-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么批量导出小红书笔记评论（含楼中楼回复）成 CSV / Excel？](https://feedmcp.com/zh/answers/export-xiaohongshu-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
