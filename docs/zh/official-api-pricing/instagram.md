---
title: "Instagram 官方 API 收费吗（2026）？Graph API 200 次/小时限额与 30 标签上限详解 | FeedMCP"
description: "2026 年 Instagram Graph API 费用与限流规则：Meta 不收费（$0），但强制专业号 + App Review，平台限额 200 次/用户/小时、7 天内最多查 30 个独立话题标签，对比 FeedMCP 免登录 $0.002–$0.003/次方案。"
canonical: "https://feedmcp.com/zh/official-api-pricing/instagram/"
---
[官方 API 价格与限制](../official-api-pricing.md) / Instagram


# Instagram 官方 API 收费吗（2026）？Graph API 200 次/小时限额与 30 标签上限详解

**Instagram Graph API 本身免费（$0），Meta 不按次收钱，但访问门槛和限流非常严**：只面向 Instagram 专业号（Business / Creator），对外服务需通过 Meta App Review 与企业验证；Hashtag Search 和 Business Discovery 受平台级限流（通常每活跃用户每小时 200 次），**7 天滚动窗口内最多查询 30 个独立话题标签**，且无法读取非专业号的公开主页或外部帖子的完整评论。使用 **FeedMCP** 无需 Meta 开发者应用、Facebook Page 绑定或审核：Instagram 账号资料 **$0.002/次**，帖子、评论、Reels 搜索与话题标签帖子均为 **$0.003/次**，视频逐字稿 **$0.006/次**；注册送 $0.10 试用额度，失败不收费。

核对日期：2026-12-07 · FeedMCP 实时价格来自 [prices.json](https://feedmcp.com/prices.json)

## Instagram官方 API 怎么收费？配额与门槛一览

Meta 对 Instagram Platform / Graph API 不收调用费，但不同能力受不同限流公式与权限审核约束：

| 官方能力 / 端点 | 费用 | 配额与速率限制 | 权限与核心限制 |
| --- | --- | --- | --- |
| Business Discovery（查外部账号） | $0 | 平台级限流：约 **200 次 × 活跃用户数 / 小时** | **仅限查询其他 Business / Creator 专业号**，查不到普通公开个人号；不可直接拉取他人帖子评论 |
| Hashtag Search（`ig_hashtag_search`） | $0 | **每 7 天最多 30 个独立话题标签**；受平台级限流 | 需绑定 Facebook Page 并通过 `Instagram Public Content Access` 审核；每个查询的标签占满 7 天配额槽 |
| 自有账号媒体、洞察与评论管理 | $0 | 按 BUC 展示量动态计算；发帖上限 100 篇/24 小时 | 仅限已授权登录的自有专业号；上线外部用户需通过 Meta App Review |
| Meta 广告资料库 API | $0 | 按账号身份验证与频控 | 需完成身份验证与开发者应用配置，返回原始复杂结构 |

## 什么时候用官方 API 就够了

- 你在做社媒排期发布、私信客服回复或自有品牌号的 Insights 报表工具，用户会主动绑定自己的专业号。
- 你只需要偶尔查少数几个品牌专业号的基础粉丝数，且能接受走完 Meta 企业验证与 App Review 流程。

## 官方 API 在哪里会卡住或够不着

- **7 天 30 个话题标签硬上限**：做电商选品、行业监测或 AI Agent 探索时，30 个独立标签一周很快用完，且缓存 ID 后再读内容依然占槽位。
- **查不到外部帖子的评论区与普通创作者**：Business Discovery 无法拉取竞品帖子下的评论与二级回复，也查不到尚未切专业号的公开账号。
- **Meta App Review + 商业验证周期长**：想要 `Instagram Public Content Access` 权限需要录屏演示、隐私政策审查和企业主体核验，独立开发者和 AI Agent 很难跑通。

## 同样需求在 FeedMCP 上的实时单价

FeedMCP 提供 9 个 Instagram 公开数据接口（另外还内置 Meta 广告库接口），无需 Meta 应用或专业号绑定，失败/超时/404 全部免费：

| 你的需求 | FeedMCP 接口 | 单价 | 千条 / 常见任务估算 | 失败与空结果规则 |
| --- | --- | --- | --- | --- |
| 查询任意公开账号资料、粉丝数与简介 | [`instagram.users.get`](https://feedmcp.com/zh/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.002** | 1,000 个账号 = $2.00 | 失败/超时/404 全部免费 |
| 拉取公开账号帖子与 Reels 列表 | [`instagram.users.posts.list`](https://feedmcp.com/zh/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.003** | 约 84 页 ≈ $0.25 / 千条帖子 | 失败/超时/404 全部免费 |
| 分页获取任意公开帖子评论列表 | [`instagram.posts.comments.list`](https://feedmcp.com/zh/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.003** | 约 50 页 ≈ $0.15 / 千条评论 | 失败/超时/404 全部免费 |
| 按话题标签查帖子（无 7 天 30 标签上限） | [`instagram.hashtags.posts.list`](https://feedmcp.com/zh/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.003** | $0.003 / 页，不限标签数量 | 失败/超时免费；空搜索计 1 次 |
| 按关键词搜索公开 Reels 短视频 | [`instagram.reels.search`](https://feedmcp.com/zh/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.003** | $0.003 / 页 | 失败/超时免费；空搜索计 1 次 |
| 提取公开 Reels / 视频字幕逐字稿 | [`instagram.posts.transcript.get`](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.006** | 1,000 条视频 = $6.00（无字幕免费） | 失败/超时/404 全部免费 |

## 3 行代码或 MCP 直接调用

注册即送 **$0.10 免费试用额度**（免绑卡，[获取 API Key](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)），也可以直接在 Claude、ChatGPT、Cursor 或 Codex 里连接远程 MCP `https://api.feedmcp.com/mcp`（支持 OAuth 2.1 免 Key 登录）。所有接口均支持 `X-Max-Price` 单次限价、24 小时 `Idempotency-Key` 防重扣和单 Key 预算上限。

### cURL

```bash
curl "https://api.feedmcp.com/v1/instagram/hashtags/posts/list?keyword=camping" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.003"
```

### 在 AI（MCP）里直接问

> 按话题标签 #camping 查一批最新 Instagram 热门帖子，挑互动最高的 2 条总结评论区反馈

## 为什么用 FeedMCP 替代自建或高门槛官方 API

- **失败、超时、404 全部不收费**：不像部分第三方 API 在平台失败或超时后照常扣费，FeedMCP 每次返回都标明 `charged` 字段。
- **无月费、余额永不过期**：按次付费，无需 $200/月固定订阅或企业年框合同，注册即送 $0.10 试用。
- **21 个平台同一套 JSON 结构**：一次接入同时覆盖海内外社媒、广告库与字幕，极省大模型上下文 Token。
- **三层防刷爆护栏**：单 Key 花费上限 + `X-Max-Price` 单次封顶 + 24 小时 `Idempotency-Key` 幂等重放免费。

## 常见问题

### 2026 年 Instagram Graph API 收费吗？

Meta 对 Instagram Graph API 不收调用费（$0）。真正限制开发者的不是钱，而是必须使用专业号、通过 Meta App Review、受每小时 200 次/用户限流以及 7 天 30 个独立话题标签上限。

### 官方 Instagram API 能获取竞品帖子下面的评论吗？

不能。官方评论接口仅限你拥有权限的自有专业号帖子。要读取任意公开 Instagram 帖子的评论和回复，可使用 FeedMCP 的 `instagram.posts.comments.list`（$0.003/页，无需登录）。

### 怎么绕开 Instagram 官方 7 天只能查 30 个标签的限制？

FeedMCP 的 `instagram.hashtags.posts.list`（$0.003/页）和 `instagram.reels.search`（$0.003/页）没有 7 天 30 个标签的配额墙，也不需要绑定 Facebook Page。

### FeedMCP 查 Instagram 需要我的 IG 账号或 Cookie 吗？

不需要。所有调用均只读取公开数据，不经过你的个人账号，失败或对象不存在不扣费。

## 官方参考来源

本页关于Instagram官方规则的说明核对于 2026-12-07，原始文档见：

- [Meta：Instagram Platform 官方文档](https://developers.facebook.com/docs/instagram-platform/)
- [Meta：Business Discovery 接口文档](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/business_discovery)
- [Meta：Instagram 话题标签搜索与 30 个上限说明](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-hashtag-search)
- [Meta Graph API 速率限制总览](https://developers.facebook.com/docs/graph-api/overview/rate-limiting/)

## 更多关于 Instagram

- [Instagram 全部 9 个接口与文档](https://feedmcp.com/zh/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Instagram MCP 接入指南](https://feedmcp.com/zh/mcp/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Meta 广告资料库 API](https://feedmcp.com/zh/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

## 其他平台官方 API 价格与限制

- [YouTube 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [TikTok 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [X（Twitter） 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Reddit 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Telegram 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [微信公众号 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [小红书 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

---

网页版: https://feedmcp.com/zh/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing
