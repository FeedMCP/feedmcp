---
title: "微信公众号官方 API 收费吗（2026）？¥300 认证费、频控与外部文章/阅读数限制全解析 | FeedMCP"
description: "2026 年微信公众号官方 API 费用与权限解析：接口免费但企业认证 ¥300/年且仅能管理自有公众号，无法读取外部公众号文章、阅读点赞数、评论或微信指数；对比 FeedMCP 免登录 $0.03/次方案。"
canonical: "https://feedmcp.com/zh/official-api-pricing/wechat/"
---
[官方 API 价格与限制](../official-api-pricing.md) / 微信公众号


# 微信公众号官方 API 收费吗（2026）？¥300 认证费、频控与外部文章/阅读数限制全解析

**微信公众号官方服务端 API 本身不按调用次数收费（$0），企业/个体工商户主体通常需缴纳 ¥300/年的微信认证审核费以开通高级接口，但官方 API 严格只允许操作你自己的公众号**——**完全无法**搜索外部公众号、拉取别人的历史文章列表、获取他人文章的阅读数/点赞/在看/精选留言或查微信指数，且自有接口受每日调用次数限制（超限报 `45009`）。使用 **FeedMCP** 无需微信扫码、无需公众号主体认证：任意公开公众号文章全文、阅读点赞在看数据、精选评论、账号资料、历史文章列表与搜一搜全部 **$0.03/次**（主体核验与微信指数 **$0.22/次**）；注册送 $0.10 试用额度（可调 3 次），失败不收费。

核对日期：2026-12-20 · FeedMCP 实时价格来自 [prices.json](https://feedmcp.com/prices.json)

## 微信公众号官方 API 怎么收费？配额与门槛一览

微信公众平台官方文档针对订阅号/服务号开放了大量运维接口，但权限边界非常清晰：只管自己、不管别人。

| 官方能力 / 项目 | 官方费用 | 配额 / 频控说明 | 核心边界与限制 |
| --- | --- | --- | --- |
| 微信认证（开通高级接口前提） | **¥300 / 次 / 年**（企业/个体户） | 每年需年审 | 未认证订阅号缺失大部分服务端能力；个人主体无法认证 |
| 草稿箱 + 自由发布（`freepublish/submit`） | $0（免费） | 新建草稿约 1,000 次/天、发布约 100 次/天（超限报 `45009`） | **仅限发到你自己的公众号** |
| 自有图文数据统计（DataCube） | $0（免费） | 按日调用次数限额 | **只能查自己公众号**的历史图文统计，无法查任何外部账号 |
| 外部公众号文章、阅读数、评论、微信指数 | **官方无此接口** | 不提供 | 官方 API 严禁读取他人公众号阅读数、点赞数、历史发文和搜一搜结果 |

## 什么时候用官方 API 就够了

- 你要给自己的认证服务号/订阅号做自动回复、自定义菜单、模板消息推送或 CMS 自动同步草稿与发布。
- 你只需要拉取自己账号的粉丝增长与图文 DataCube 报表。

## 官方 API 在哪里会卡住或够不着

- **读不了任意外部 `mp.weixin.qq.com` 链接正文与阅读数**：把一篇竞品公众号文章链接丢给 AI 或业务系统时，官方 API 完全无解；自己抓页面又容易遇到反爬、无阅读数或 `200013` 频控。
- **查不到行业竞品历史文章列表与精选留言**：做行业监测、竞品周报或知识库沉淀需要按公众号拉历史发文并抓取读者精选留言，官方 API 与开源 `wewe-rss` 均无法提供完整阅读数与留言。
- **没有微信搜一搜文章搜索与微信指数接口**：按关键词全网检索公众号文章、核验公众号背后企业主体、以及查近 30 天微信指数热度都不在官方开放 API 内。

## 同样需求在 FeedMCP 上的实时单价

FeedMCP 提供 8 个微信公众号接口 + 3 个微信搜一搜/微信指数接口（全部免微信扫码登录，失败/超时/404 不收费）：

| 你的需求 | FeedMCP 接口 | 单价 | 千条 / 常见任务估算 | 失败与空结果规则 |
| --- | --- | --- | --- | --- |
| 按文章链接提取公众号全文、标题、封面与发布时间 | [`wechat_mp.articles.get`](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.03（自动选择备用线路时 $0.05 / $0.06 / $0.08）** | 1,000 次基础调用 $30.00 | 失败/超时/404 全部免费 |
| 获取文章阅读数、点赞、在看、转发、收藏与评论数 | [`wechat_mp.articles.stats`](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.03（自动选择备用线路时 $0.05）** | 1,000 次基础调用 $30.00 | 失败/超时/404 全部免费 |
| 分页获取指定公众号历史文章列表 | [`wechat_mp.accounts.articles.list`](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.03（自动选择备用线路时 $0.06）** | 1,000 次基础调用 $30.00 | 失败/超时/404 全部免费 |
| 获取文章下方读者精选留言列表 | [`wechat_mp.articles.comments.list`](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.03** | 1,000 次基础调用 $30.00 | 失败/超时/404 全部免费 |
| 按关键词全网搜索公众号公开文章 | [`wechat_mp.articles.search`](https://feedmcp.com/zh/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.03（自动选择备用线路时 $0.05 / $0.11）** | 1,000 次基础调用 $30.00 | 失败/超时免费；空搜索计 1 次 |
| 查询公众号认证企业主体信息 | [`wechat_mp.accounts.owner.get`](https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.22** | 1,000 次基础调用 $220.00 | 失败/超时/404 全部免费 |
| 查询关键词历史微信指数热度趋势 | [`wechat.index.history`](https://feedmcp.com/zh/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.22** | 1,000 次基础调用 $220.00 | 失败/超时免费；空搜索计 1 次 |

## 3 行代码或 MCP 直接调用

注册即送 **$0.10 免费试用额度**（免绑卡，[获取 API Key](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)），也可以直接在 Claude、ChatGPT、Cursor 或 Codex 里连接远程 MCP `https://api.feedmcp.com/mcp`（支持 OAuth 2.1 免 Key 登录）。所有接口均支持 `X-Max-Price` 单次限价、24 小时 `Idempotency-Key` 防重扣和单 Key 预算上限。

### cURL

```bash
curl "https://api.feedmcp.com/v1/wechat_mp/articles/search?keyword=%E9%9C%B2%E8%90%A5" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.03"
```

### 在 AI（MCP）里直接问

> 在微信公众号里搜索最近一周关于「AI Agent」的热门文章，挑 3 篇拉取全文和阅读点赞数整理成简报

## 为什么用 FeedMCP 替代自建或高门槛官方 API

- **失败、超时、404 全部不收费**：不像部分第三方 API 在平台失败或超时后照常扣费，FeedMCP 每次返回都标明 `charged` 字段。
- **无月费、余额永不过期**：按次付费，无需 $200/月固定订阅或企业年框合同，注册即送 $0.10 试用。
- **21 个平台同一套 JSON 结构**：一次接入同时覆盖海内外社媒、广告库与字幕，极省大模型上下文 Token。
- **三层防刷爆护栏**：单 Key 花费上限 + `X-Max-Price` 单次封顶 + 24 小时 `Idempotency-Key` 幂等重放免费。

## 常见问题

### 微信公众号官方 API 收费吗？

接口调用本身免费，企业/个体户主体通常需交 ¥300/年微信认证费才能开通高级接口；但官方 API 只能管理你自己的公众号，查不了外部账号的文章或阅读数。

### 为什么微信官方 API 拿不到别人的文章阅读数和历史发文？

出于平台封闭生态与数据保护，微信公众平台 DataCube 和内容接口仅向账号管理员本人开放。如果需要给 AI 或数据分析读取任意公开公众号正文、阅读点赞和精选留言，可使用 FeedMCP（$0.03/次，免登录）。

### 跟开源的 wewe-rss 比，FeedMCP 有什么区别？

wewe-rss 依赖个人微信读书/登录态，容易遇到 `200013` 频控掉线，且拿不到文章阅读数、点赞数和精选评论；FeedMCP 免扫码登录、支持阅读点赞统计与评论提取，且原生支持远程 MCP。

### 用 FeedMCP 查公众号，链接失效或文章被删会扣费吗？

不会。文章已删除、链接无效、超时或上游报错均返回 `charged: false`，不扣费。

## 官方参考来源

本页关于微信公众号官方规则的说明核对于 2026-12-20，原始文档见：

- [微信公众平台：开发者文档总览](https://developers.weixin.qq.com/doc/offiaccount/Getting_Started/Overview.html)
- [微信公众平台：接口调用频次限制与 45009 说明](https://developers.weixin.qq.com/doc/offiaccount/Message_Management/API_Call_Limits.html)
- [微信公众平台：发布能力（Free Publish）文档](https://developers.weixin.qq.com/doc/offiaccount/Publish/Publish.html)
- [微信公众平台官网](https://mp.weixin.qq.com/)

## 更多关于 微信公众号

- [微信公众号全部 8 个接口](https://feedmcp.com/zh/apis/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [微信搜一搜与微信指数接口](https://feedmcp.com/zh/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [微信公众号数据方案对比](https://feedmcp.com/zh/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [微信 200013 频控报错替代方案](https://feedmcp.com/zh/answers/wechat-error-200013-rate-limit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

## 其他平台官方 API 价格与限制

- [YouTube 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [TikTok 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Instagram 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [X（Twitter） 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Reddit 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Telegram 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [小红书 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

---

网页版: https://feedmcp.com/zh/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing
