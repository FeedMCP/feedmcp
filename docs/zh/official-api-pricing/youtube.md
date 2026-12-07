---
title: "YouTube 官方 API 收费吗（2026）？10,000 配额、100 次搜索上限与字幕限制全解析 | FeedMCP"
description: "2026 年 YouTube Data API v3 配额费用详解：免费但每天仅 10,000 单位（search.list 每次耗 100 单位、captions.download 仅限有编辑权限视频），对比 FeedMCP 按次付费（$0.002 起、字幕 $0.006）。"
canonical: "https://feedmcp.com/zh/official-api-pricing/youtube/"
---
[官方 API 价格与限制](../official-api-pricing.md) / YouTube


# YouTube 官方 API 收费吗（2026）？10,000 配额、100 次搜索上限与字幕限制全解析

**YouTube Data API v3 不收调用费（$0），但每个 Google Cloud 项目默认每天只有 10,000 配额单位**——按太平洋时间午夜重置，其中 `search.list` 每次消耗 100 单位（每天最多 100 页搜索），而 `captions.download` 消耗 200 单位且只允许下载你有编辑权限的视频字幕，扩容必须提交 Google 合规审核。使用 **FeedMCP** 无需 Google Cloud 项目或配额申请：YouTube 搜索、视频详情、频道列表和评论均为 **$0.002/次**，公开视频字幕/逐字稿为 **$0.006/次**；注册送 $0.10 试用额度（可调 50 次搜索），失败、超时和对象不存在全部不收费。

核对日期：2026-12-07 · FeedMCP 实时价格来自 [prices.json](https://feedmcp.com/prices.json)

## YouTube官方 API 怎么收费？配额与门槛一览

Google 不对 YouTube Data API v3 按美元收费，而是用「配额单位（Quota Units）」限流。每次请求（包含部分无效请求和每一页翻页）都会扣除单位：

| 官方方法 | 用途 | 单次配额消耗 | 默认 10,000 单位/天上限 |
| --- | --- | --- | --- |
| `search.list` | 按关键词搜索视频、频道或播放列表 | **100 单位** | 最多 **100 页搜索/天**（不留余额给其他接口） |
| `videos.list` | 按视频 ID 查标题、播放量、点赞与详情 | 1 单位 | 与其他接口共享 10,000 单位 |
| `commentThreads.list` | 按视频 ID 查顶层评论（每次最多 100 条） | 1 单位 | 与其他接口共享 10,000 单位 |
| `channels.list` / `playlistItems.list` | 查频道信息及其上传视频列表 | 1 单位 | 与其他接口共享 10,000 单位 |
| `captions.list` | 列出视频有哪些字幕轨道 | 50 单位 | 最多 200 次/天 |
| `captions.download` | 下载字幕轨道文本 | **200 单位** | 最多 50 次/天，且**仅限有编辑权限的视频** |

## 什么时候用官方 API 就够了

- 你手里已经有明确的视频 ID 或频道 ID，只需要每天刷几百到几千次 `videos.list`、`channels.list` 或 `commentThreads.list`（1 单位/次，10,000 免费额度绰绰有余）。
- 你需要管理或上传自己账号的视频、修改播放列表或读取 YouTube Analytics 私有后台报表。

## 官方 API 在哪里会卡住或够不着

- **关键词搜索很快撞墙**：`search.list` 每次 100 单位，监控 30 个关键词、每个翻 3 页就要 9,000 单位，几乎占满整天默认配额。
- **无法提取任意公开视频字幕**：官方 `captions.download` 要求你对目标视频具备字幕编辑权限，无法给 AI Agent 或竞品分析用来读取外部创作者的公开视频逐字稿。
- **配额扩容要走合规审计**：申请超过 10,000 单位/天必须填写 Audit and Quota Extension Form 并说明数据存储、展示与合规细节，审批周期不可控。

## 同样需求在 FeedMCP 上的实时单价

FeedMCP 提供 8 个 YouTube 公开数据接口，按次付费、无每日配额上限，所有平台返回同一套 JSON 字段，失败/超时/无字幕不扣费：

| 你的需求 | FeedMCP 接口 | 单价 | 千条 / 常见任务估算 | 失败与空结果规则 |
| --- | --- | --- | --- | --- |
| 按关键词搜索视频（每页约 20 条） | [`youtube.videos.search`](https://feedmcp.com/zh/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.002** | 约 50 页 ≈ $0.10 / 千条视频 | 失败/超时免费；空搜索计 1 次 |
| 获取单个视频详情与播放/点赞统计 | [`youtube.videos.get`](https://feedmcp.com/zh/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.002** | 1,000 条视频 = $2.00 | 失败/超时/404 全部免费 |
| 拉取视频评论列表（按页） | [`youtube.videos.comments.list`](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.002** | 约 50 页 ≈ $0.10 / 千条评论 | 失败/超时/404 全部免费 |
| 提取任意公开视频逐字稿与时间戳字幕 | [`youtube.videos.transcript.get`](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.006** | 1,000 条视频 = $6.00（无字幕免费） | 失败/超时/404 全部免费 |
| 获取频道最新/热门视频列表 | [`youtube.channels.videos.list`](https://feedmcp.com/zh/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.002** | 约 34 页 ≈ $0.068 / 千条视频 | 失败/超时/404 全部免费 |
| 获取频道资料与订阅数 | [`youtube.channels.get`](https://feedmcp.com/zh/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.002** | 1,000 个频道 = $2.00 | 失败/超时/404 全部免费 |

## 3 行代码或 MCP 直接调用

注册即送 **$0.10 免费试用额度**（免绑卡，[获取 API Key](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)），也可以直接在 Claude、ChatGPT、Cursor 或 Codex 里连接远程 MCP `https://api.feedmcp.com/mcp`（支持 OAuth 2.1 免 Key 登录）。所有接口均支持 `X-Max-Price` 单次限价、24 小时 `Idempotency-Key` 防重扣和单 Key 预算上限。

### cURL

```bash
curl "https://api.feedmcp.com/v1/youtube/videos/transcript/get?id=Hz033eUq6Qw" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.006"
```

### 在 AI（MCP）里直接问

> 提取这条 YouTube 视频（Hz033eUq6Qw）的完整字幕，并结合热评总结观众最关心的 5 个问题

## 为什么用 FeedMCP 替代自建或高门槛官方 API

- **失败、超时、404 全部不收费**：不像部分第三方 API 在平台失败或超时后照常扣费，FeedMCP 每次返回都标明 `charged` 字段。
- **无月费、余额永不过期**：按次付费，无需 $200/月固定订阅或企业年框合同，注册即送 $0.10 试用。
- **21 个平台同一套 JSON 结构**：一次接入同时覆盖海内外社媒、广告库与字幕，极省大模型上下文 Token。
- **三层防刷爆护栏**：单 Key 花费上限 + `X-Max-Price` 单次封顶 + 24 小时 `Idempotency-Key` 幂等重放免费。

## 常见问题

### 2026 年 YouTube Data API v3 收费吗？

不收调用费，但每个 Google Cloud 项目默认每天限 10,000 配额单位。`videos.list` 等读取接口耗 1 单位，但 `search.list` 耗 100 单位（每天最多 100 页搜索），扩容需要通过 Google 合规审核。

### 用 YouTube 官方 API 能下载别人的公开视频字幕吗？

不能。官方 `captions.download` 要求你拥有该视频的字幕编辑权限且消耗 200 单位/次。如果需要给 AI 或脚本提取任意公开 YouTube 视频逐字稿，可调用 FeedMCP 的 `youtube.videos.transcript.get`（$0.006/次，无字幕不扣费）。

### 超过每天 100 次 YouTube 搜索怎么办？

要么向 Google 提交 Audit and Quota Extension Form 等待人工审核扩容，要么使用按次付费接口：FeedMCP 的 `youtube.videos.search` 每次 $0.002，没有每日配额上限，也不需要配置 Google Cloud。

### 通过 FeedMCP 调 YouTube 接口，失败或没有字幕会扣钱吗？

不会。参数错误、平台报错、超时、视频不存在或没有可用字幕都返回 `charged: false`，不扣任何费用。

## 官方参考来源

本页关于YouTube官方规则的说明核对于 2026-12-07，原始文档见：

- [YouTube Data API：快速入门与配额说明](https://developers.google.com/youtube/v3/getting-started)
- [YouTube Data API：各接口配额消耗计算表](https://developers.google.com/youtube/v3/determine_quota_cost)
- [YouTube Data API：search.list 文档](https://developers.google.com/youtube/v3/docs/search/list)
- [YouTube Data API：captions.download 权限说明](https://developers.google.com/youtube/v3/docs/captions/download)
- [YouTube API 服务：配额扩容与合规审核](https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits)

## 更多关于 YouTube

- [YouTube 全部 8 个接口与文档](https://feedmcp.com/zh/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [YouTube MCP 接入指南](https://feedmcp.com/zh/mcp/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [跨平台视频字幕提取 API](https://feedmcp.com/zh/roles/transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

## 其他平台官方 API 价格与限制

- [TikTok 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Instagram 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [X（Twitter） 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Reddit 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Telegram 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [微信公众号 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [小红书 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

---

网页版: https://feedmcp.com/zh/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing
