---
title: "TikTok 官方 API 收费吗（2026）？Display、Research 与商业内容 API 门槛全解析 | FeedMCP"
description: "2026 年 TikTok 官方 API 费用与权限解析：全部免费（$0），但 Display API 只读授权用户自身数据、Research API 仅限欧美高校非商业研究（1,000 次/天），商业公开数据看 FeedMCP $0.002/次方案。"
canonical: "https://feedmcp.com/zh/official-api-pricing/tiktok/"
---
[官方 API 价格与限制](../official-api-pricing.md) / TikTok


# TikTok 官方 API 收费吗（2026）？Display、Research 与商业内容 API 门槛全解析

**TikTok 官方开发者 API 全部免费（$0），但没有面向商业开发者开放「搜索全网公开视频、评论或 TikTok Shop」的官方接口**：Display API 只能读取完成 OAuth 登录的用户自己的账号与视频（600 次/分钟），Research API 仅审批欧美等地高校与非营利学术机构（默认 1,000 次/天、严禁商业用途），Commercial Content API 主要聚焦欧盟等地区广告透明数据。使用 **FeedMCP** 无需应用审核或 TikTok 账号：15 个 TikTok 接口覆盖视频搜索/详情/评论/热榜（**$0.002/次**）、广告库与 TikTok Shop 商品/评价（**$0.004/次**）、视频逐字稿（**$0.006/次**）；注册送 $0.10 试用额度（可调 50 次），失败不收费。

核对日期：2026-12-08 · FeedMCP 实时价格来自 [prices.json](https://feedmcp.com/prices.json)

## TikTok官方 API 怎么收费？配额与门槛一览

TikTok 官方按产品线拆分了四套 API，都不收钱，真正的「成本」是严格的准入资格与人工审核：

| 官方 API | 费用 | 免费配额 / 速率限制 | 资格与核心限制 |
| --- | --- | --- | --- |
| Display API（Login Kit） | $0（免费） | 每端点 600 次/分钟（滑动窗口） | **仅可读已 OAuth 授权登录你应用的单个用户自身资料与视频**，不能查其他公开账号 |
| Research API | $0（免费） | 默认 1,000 次/天、100,000 条记录/天 | **仅限受审高校与非营利学术研究人员**（美/欧/加/巴西等），严禁商业公司使用，审批常需约 4 周 |
| Content Posting API | $0（免费） | 约 6 次初始化/分钟、单账号约 15 帖/天 | 未通过人工 UX 审核的应用只能发私密视频（`SELF_ONLY`），且 24 小时限 5 个测试用户 |
| Commercial Content API | $0（免费） | 按申请核准 | 需申请审核（约 1–2 周），主要覆盖付费广告与商业内容透明元数据，不含自然内容搜索或 TikTok Shop 评论 |

## 什么时候用官方 API 就够了

- 你在做创作者工具或排期发布 SaaS，用户会主动通过 TikTok Login Kit 授权登录你的应用来发布或查看自己的视频。
- 你是合规高校/非营利研究机构，研究周期充裕且完全不涉及商业产品或广告投放。

## 官方 API 在哪里会卡住或够不着

- **商业团队无法搜公开视频与评论**：Research API 明确拒绝商业主体，Display API 无法读取未授权的外部创作者视频、评论或热榜。
- **没有官方视频逐字稿与 TikTok Shop 评价接口**：跨境选品、达人拆解和 AI 内容分析所需的 TikTok Shop 商品/买家差评、视频逐字稿都不在开放 API 内。
- **审核周期长且沙盒受限**：无论是 Research API 提案还是 Content Posting UX 审核，动辄数周且随时可能因场景不符被拒。

## 同样需求在 FeedMCP 上的实时单价

FeedMCP 提供 15 个 TikTok 公开数据接口（含广告库、视频字幕与 TikTok Shop），无月费、免审核，失败或空记录（非搜索）不收费：

| 你的需求 | FeedMCP 接口 | 单价 | 千条 / 常见任务估算 | 失败与空结果规则 |
| --- | --- | --- | --- | --- |
| 按关键词搜公开视频（支持地区/时间筛选） | [`tiktok.videos.search`](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.002** | 约 50 页 ≈ $0.10 / 千条视频 | 失败/超时免费；空搜索计 1 次 |
| 分页导出视频评论（含点赞与回复数） | [`tiktok.videos.comments.list`](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.002** | 约 50 页 ≈ $0.10 / 千条评论 | 失败/超时/404 全部免费 |
| 获取指定创作者公开视频列表 | [`tiktok.users.videos.list`](https://feedmcp.com/zh/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.002** | 约 50 页 ≈ $0.10 / 千条视频 | 失败/超时/404 全部免费 |
| 提取 TikTok 视频逐字稿与时间轴字幕 | [`tiktok.videos.transcript.get`](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.006** | 1,000 条视频 = $6.00（无字幕免费） | 失败/超时/404 全部免费 |
| 按关键词/广告主/国家检索 TikTok 广告库 | [`tiktok.ads.search`](https://feedmcp.com/zh/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.004** | 约 50 页 ≈ $0.20 / 千条广告 | 失败/超时免费；空搜索计 1 次 |
| 拉取 TikTok Shop 商品真实买家评价 | [`tiktok.shop.products.reviews.list`](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.004** | 按页计费，$0.004/页 | 失败/超时/404 全部免费 |

## 3 行代码或 MCP 直接调用

注册即送 **$0.10 免费试用额度**（免绑卡，[获取 API Key](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)），也可以直接在 Claude、ChatGPT、Cursor 或 Codex 里连接远程 MCP `https://api.feedmcp.com/mcp`（支持 OAuth 2.1 免 Key 登录）。所有接口均支持 `X-Max-Price` 单次限价、24 小时 `Idempotency-Key` 防重扣和单 Key 预算上限。

### cURL

```bash
curl "https://api.feedmcp.com/v1/tiktok/videos/search?keyword=camping&region=US" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.002"
```

### 在 AI（MCP）里直接问

> 搜一下美国区 TikTok 最近关于 camping 的高互动视频，再挑最火那条抓评论总结观众痛点

## 为什么用 FeedMCP 替代自建或高门槛官方 API

- **失败、超时、404 全部不收费**：不像部分第三方 API 在平台失败或超时后照常扣费，FeedMCP 每次返回都标明 `charged` 字段。
- **无月费、余额永不过期**：按次付费，无需 $200/月固定订阅或企业年框合同，注册即送 $0.10 试用。
- **21 个平台同一套 JSON 结构**：一次接入同时覆盖海内外社媒、广告库与字幕，极省大模型上下文 Token。
- **三层防刷爆护栏**：单 Key 花费上限 + `X-Max-Price` 单次封顶 + 24 小时 `Idempotency-Key` 幂等重放免费。

## 常见问题

### TikTok 官方 API 2026 年怎么收费？

TikTok 官方的 Display API、Research API、Content Posting API 和 Commercial Content API 全部免费（$0），没有美元计费套餐；限制在于商业公司无法申请 Research API，Display API 也只能读授权用户本人数据。

### 商业产品怎么合法合规地获取 TikTok 公开搜索、评论和 TikTok Shop 数据？

官方没有面向商业团队的公开数据接口。你可以直接使用 FeedMCP 的 15 个只读公开接口（视频搜索/评论/热榜 $0.002/次，TikTok 广告库与 TikTok Shop $0.004/次），无需 TikTok 账号或审核。

### FeedMCP 能同时覆盖海外 TikTok 和国内抖音吗？

可以。同一把 API Key 和同一个远程 MCP 地址同时包含 15 个 TikTok 接口和 29 个抖音接口（含星图与巨量算数），返回完全一致的 JSON 对象格式。

### 调用 TikTok 字幕或评论接口，如果视频已删除或没字幕会扣费吗？

不扣费。对象不存在、无字幕、超时或平台报错均返回 `charged: false`。

## 官方参考来源

本页关于TikTok官方规则的说明核对于 2026-12-08，原始文档见：

- [TikTok Display API 官方文档](https://developers.tiktok.com/products/display-api/)
- [TikTok Research API 申请与限制说明](https://developers.tiktok.com/products/research-api/)
- [TikTok Content Posting API 文档](https://developers.tiktok.com/products/content-posting-api/)
- [TikTok Commercial Content API 文档](https://developers.tiktok.com/products/commercial-content-api/)
- [TikTok API v2 速率限制文档](https://developers.tiktok.com/doc/tiktok-api-v2-rate-limit/)

## 更多关于 TikTok

- [TikTok 全部 15 个接口与文档](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [TikTok MCP 接入指南](https://feedmcp.com/zh/mcp/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [抖音与 TikTok 数据 API 选型对比](https://feedmcp.com/zh/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

## 其他平台官方 API 价格与限制

- [YouTube 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Instagram 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [X（Twitter） 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Reddit 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Telegram 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [微信公众号 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [小红书 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

---

网页版: https://feedmcp.com/zh/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing
