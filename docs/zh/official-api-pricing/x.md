---
title: "X（Twitter）官方 API 收费标准（2026）：按量单价 $0.005/条与旧套餐变动全解析 | FeedMCP"
description: "2026 年 X（Twitter）官方 API 最新收费：旧 Free、Basic（$200/月）与 Pro（$5,000/月）已下线，全面转为预购点数按条收费（读推文 $0.005/条=$5/千条、读用户 $0.01/条=$10/千条），对比 FeedMCP 搜索 $0.005/页（约 $0.25/千条）与 $0.0003/条方案。"
canonical: "https://feedmcp.com/zh/official-api-pricing/x/"
---
[官方 API 价格与限制](../official-api-pricing.md) / X（Twitter）


# X（Twitter）官方 API 收费标准（2026）：按量单价 $0.005/条与旧套餐变动全解析

**2026 年 X（Twitter）官方 API 没有常驻免费读数据档位**：X 已逐步下线旧版 Free、Basic（$200/月）和 Pro（$5,000/月）固定套餐，全面转向开发者控制台预购点数的按量计费——**每读取 1 条推文收 $0.005（每千条 $5.00），每读取 1 个用户资料/关注列表成员收 $0.010（每千人 $10.00），普通发帖 $0.015/次（带链接发帖 $0.20/次）**，且月读超过 300 万条仍需签企业合同。对于只读公开数据的脚本和 AI Agent，**FeedMCP** 的 X 关键词搜索为 **$0.005/页**（按约 20 条/页估算，约 **$0.25/千条搜索推文**），帖子详情、回复和 X 长文为 **$0.002/次**，引用、提及与完整对话串按条仅 **$0.0003/条**（**$0.30/千条**，比官方低 94%）；注册送 $0.10 试用额度，失败不收费。

核对日期：2026-12-09 · FeedMCP 实时价格来自 [prices.json](https://feedmcp.com/prices.json)

## X（Twitter）官方 API 怎么收费？配额与门槛一览

在 X Developer Console 当前的按量点数费率表下，哪怕不再交固定月费，高频读取推文和用户列表的单价依然高昂（同一 24 小时 UTC 窗口内重读同条资源通常只计一次）：

| X 官方资源 / 操作 | 官方按量单价 | 每 1,000 条等效费用 | 补充说明 |
| --- | --- | --- | --- |
| 读取推文（Post Read） | **$0.005 / 条** | **$5.00** | 搜索、时间线、回复等按返回推文条数逐条扣费 |
| 读取用户 / 粉丝 / 关注（User Read） | **$0.010 / 个** | **$10.00** | 拉 1,000 个粉丝或关注列表即花 $10 |
| 读取自有账号数据（Owned Reads） | $0.001 / 条 | $1.00 | 仅限读取应用自己授权账号的帖子、提及或书签 |
| 发布普通推文 / 私信 | $0.015 / 次 | $15.00 | 带外部 URL 链接的发帖高达 **$0.200 / 次** |
| 月度上限与企业版（Enterprise） | 上限 300 万读/月 | 企业定制报价 | 旧 Basic（$200/月）与 Pro（$5,000/月）已停售迁移；超 300 万读需联系企业销售 |

## 什么时候用官方 API 就够了

- 你的产品必须代表用户执行写操作：发推文、发回复、发私信、删帖或管理书签。
- 你需要毫秒级实时 Filtered Stream 推送，或仅极低频地读取你自己账号的数据（Owned Reads $0.001/条）。

## 官方 API 在哪里会卡住或够不着

- **读 1,000 条推文就要 $5、读 1,000 个粉丝要 $10**：给 AI Agent 跑一次竞品监测或舆情检索，拉 20 页搜索（约 400 条推文）在 X 官方要 $2.00，在 FeedMCP 约 $0.10。
- **没有 X 长文完整提取与视频逐字稿**：除了纯推文，AI 常用的 X Articles 长文全文和 X 视频字幕逐字稿都需要额外拼装或自行转写。
- **企业门槛高、缺少跨平台统一 Schema**：如果你同时还要查 Reddit、YouTube、TikTok 或小红书，X 官方只能单独维护一套认证和数据结构。

## 同样需求在 FeedMCP 上的实时单价

FeedMCP 提供 21 个只读 X（Twitter）公开数据接口，按页或按极低单条计费，失败/404 全免费，支持 `X-Max-Price` 控价：

| 你的需求 | FeedMCP 接口 | 单价 | 千条 / 常见任务估算 | 失败与空结果规则 |
| --- | --- | --- | --- | --- |
| 按关键词搜索推文（每页约 20 条） | [`x.posts.search`](https://feedmcp.com/zh/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.005** | 约 50 页 ≈ **$0.25**（官方 $5.00） | 失败/超时免费；空搜索计 1 次 |
| 拉取公开账号推文时间线（每页约 20 条） | [`x.users.posts.list`](https://feedmcp.com/zh/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.002** | 约 50 页 ≈ **$0.10**（官方 $5.00） | 失败/超时/404 全部免费 |
| 分页获取账号粉丝列表 | [`x.users.followers.list`](https://feedmcp.com/zh/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.002** | 约 50 页 ≈ **$0.10**（官方 $10.00） | 失败/超时/404 全部免费 |
| 读取完整对话串（按实际返回条数计费） | [`x.posts.thread.list`](https://feedmcp.com/zh/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.0003/条（每次 $0.0003–0.015）** | 1,000 条 = **$0.30**（官方 $5.00） | 失败/超时/404 全部免费 |
| 获取推文引用列表（按条计费） | [`x.posts.quotes.list`](https://feedmcp.com/zh/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.0003/条（每次 $0.0003–0.006）** | 1,000 条 = **$0.30**（官方 $5.00） | 失败/超时/404 全部免费 |
| 读取 X Articles 长文完整正文 | [`x.posts.article.get`](https://feedmcp.com/zh/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.002** | 1,000 篇 = $2.00 | 失败/超时/404 全部免费 |
| 提取 X 视频推文字幕逐字稿 | [`x.posts.transcript.get`](https://feedmcp.com/zh/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.006** | 1,000 条 = $6.00（无字幕免费） | 失败/超时/404 全部免费 |

## 3 行代码或 MCP 直接调用

注册即送 **$0.10 免费试用额度**（免绑卡，[获取 API Key](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)），也可以直接在 Claude、ChatGPT、Cursor 或 Codex 里连接远程 MCP `https://api.feedmcp.com/mcp`（支持 OAuth 2.1 免 Key 登录）。所有接口均支持 `X-Max-Price` 单次限价、24 小时 `Idempotency-Key` 防重扣和单 Key 预算上限。

### cURL

```bash
curl "https://api.feedmcp.com/v1/x/posts/search?keyword=camping" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.005"
```

### 在 AI（MCP）里直接问

> 搜索 X 上最近关于 AI coding agents 的高赞推文，并把讨论最热的一条完整对话串拉出来总结观点

## 为什么用 FeedMCP 替代自建或高门槛官方 API

- **失败、超时、404 全部不收费**：不像部分第三方 API 在平台失败或超时后照常扣费，FeedMCP 每次返回都标明 `charged` 字段。
- **无月费、余额永不过期**：按次付费，无需 $200/月固定订阅或企业年框合同，注册即送 $0.10 试用。
- **21 个平台同一套 JSON 结构**：一次接入同时覆盖海内外社媒、广告库与字幕，极省大模型上下文 Token。
- **三层防刷爆护栏**：单 Key 花费上限 + `X-Max-Price` 单次封顶 + 24 小时 `Idempotency-Key` 幂等重放免费。

## 常见问题

### 2026 年 X（Twitter）官方 API 还有免费版或 $200/月 Basic 版吗？

已下线。X 在 2026 年全面改用按量预购点数制：读推文 $0.005/条（$5/千条）、读用户 $0.01/条（$10/千条）、发帖 $0.015/次（带链接 $0.20/次），没有常驻免费读数据档位。

### 读 1,000 条 X 推文，官方 API 和 FeedMCP 分别花多少钱？

X 官方按 $0.005/条收 **$5.00**；FeedMCP 按页调用 `x.posts.search`（$0.005/页，每页约 20 条）拉 1,000 条约 **$0.25**，按条接口（引用/提及/对话串）为 $0.0003/条，1,000 条明确为 **$0.30**。

### FeedMCP 的 X 接口支持按条计费是什么意思？

`x.posts.quotes.list`、`x.users.mentions.list`、`x.posts.thread.list`（$0.0003/条）和 `x.users.search`（$0.0004/条）按实际返回的条数结算，有单次下限和上限，返回少就花得更少，404 或失败不收费。

### 如果需要代发推文或发私信，应该用哪个？

必须用 X 官方 API。FeedMCP 只提供公开数据的只读访问，不支持发帖、点赞或私信。

## 官方参考来源

本页关于X（Twitter）官方规则的说明核对于 2026-12-09，原始文档见：

- [X 官方 API 定价文档](https://docs.x.com/x-api/getting-started/pricing)
- [X 官方 API 速率限制说明](https://docs.x.com/x-api/fundamentals/rate-limits)
- [X 开发者门户产品页](https://developer.x.com/en/portal/products)

## 更多关于 X（Twitter）

- [X（Twitter）全部 21 个接口与文档](https://feedmcp.com/zh/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [X 按条计费省钱指南](https://feedmcp.com/zh/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [X（Twitter）API 成本对比专题](https://feedmcp.com/zh/compare/x-twitter-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

## 其他平台官方 API 价格与限制

- [YouTube 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [TikTok 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Instagram 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Reddit 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Telegram 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [微信公众号 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [小红书 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

---

网页版: https://feedmcp.com/zh/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing
