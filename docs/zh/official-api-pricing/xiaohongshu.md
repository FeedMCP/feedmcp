---
title: "小红书官方 API 收费吗（2026）？开放平台、聚光与蒲公英准入门槛全解析 | FeedMCP"
description: "2026 年小红书官方开放平台与蒲公英 API 规则解析：无直接调用费，但仅面向认证企业商家（ERP/订单）和可投状态的聚光/蒲公英商业端口，官方不提供全网公开笔记搜索或评论接口；对比 FeedMCP 免 Cookie $0.03–$0.04/次方案。"
canonical: "https://feedmcp.com/zh/official-api-pricing/xiaohongshu/"
---
[官方 API 价格与限制](../official-api-pricing.md) / 小红书


# 小红书官方 API 收费吗（2026）？开放平台、聚光与蒲公英准入门槛全解析

**小红书官方开放平台本身不按调用次数收费（$0），但它根本没有面向普通开发者提供「全网公开笔记搜索、他人笔记详情或评论抓取」的接口**：官方开放平台（`open.xiaohongshu.com`）仅服务企业认证的小红书电商商家（商品、订单、ERP），商业开放平台（聚光 / 蒲公英 API）则要求认证企业专业号、具备可投状态的聚光广告账户或代理商主账号审批，且只开放自有授权数据。使用 **FeedMCP** 无需企业资质、个人扫码或维护易触发 461 滑块的 Cookie：22 个小红书接口中，笔记详情、评论、二级回复、博主资料与博主笔记列表均为 **$0.03/次**（笔记详情主线路失败、改走备用线路时 $0.10），笔记搜索与 15 个蒲公英达人/关键词商业接口为 **$0.04/次**；注册送 $0.10 试用额度，失败和 404 不收费。

核对日期：2026-12-22 · FeedMCP 实时价格来自 [prices.json](https://feedmcp.com/prices.json)

## 小红书官方 API 怎么收费？配额与门槛一览

小红书把官方接口严格按「电商商家」「商业广告（聚光）」「达人种草（蒲公英）」三条企业线隔离，均不面向公开内容检索：

| 官方平台 / 体系 | 官方费用 | 准入门槛 | 能做什么 / 不能做什么 |
| --- | --- | --- | --- |
| 小红书电商开放平台（`open.xiaohongshu.com`） | $0（企业商家/服务商资质） | 企业主体 + 入驻小红书店铺或通过审核的 ERP 服务商 | 仅限管理**自有/授权店铺**的商品、库存、订单与物流；无公开笔记搜索或评论接口 |
| 聚光商业开放平台（Marketing API） | $0（需广告账户消耗/资质） | 通过聚光推广资质审核且处于**可投状态**的品牌/代理商账号 | 仅限拉取**自家投放**的广告计划、创意报表与转化回传；不可查全网竞品笔记 |
| 蒲公英官方合作平台（PGY） | $0（企业专业号认证费另计） | 认证企业专业号 + 商业代理商/品牌主账号内部审批 | 面向合作订单与投放对接；普通个人、海外团队或独立 AI 应用无法开通 |
| 全网公开笔记搜索与竞品评论 API | **官方不提供** | 无自助申请通道 | 官方开放平台明确不提供搜索他人公开笔记、批量导出他人评论的能力 |

## 什么时候用官方 API 就够了

- 你在小红书开了品牌旗舰店或企业店，需要把店铺商品和订单对接到自家 ERP / 履约系统。
- 你是品牌投放团队或代理商，需要通过聚光 Marketing API 自动化管理自家广告出价与归因报表。

## 官方 API 在哪里会卡住或够不着

- **官方彻底不开放公开笔记搜索与评论提取**：做品牌舆情、用户痛点挖掘、选品调研或给 AI Agent 读小红书帖子时，官方开放平台没有任何对应接口。
- **自建爬虫卡在 `xsec_token`、461 滑块与封小号**：使用开源爬虫需要频繁扫码换 Cookie，稍有并发就会遇到 461 验证码拦截甚至封禁个人账号。
- **传统数据分析 SaaS 年费高且不支持 AI / API 自动化**：千瓜、蝉小红等工具主打网页人工看榜，年费动辄数千到数万元，且难以低成本接入 Claude / Cursor / 自动化脚本。

## 同样需求在 FeedMCP 上的实时单价

FeedMCP 提供 22 个小红书公开与蒲公英数据接口（无需登录、无月费，失败/超时/404 不收费）：

| 你的需求 | FeedMCP 接口 | 单价 | 千条 / 常见任务估算 | 失败与空结果规则 |
| --- | --- | --- | --- | --- |
| 按关键词搜公开笔记（综合/最新/最多点赞，多上游自动兜底） | [`xiaohongshu.notes.search`](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12）** | 1,000 次基础调用 $40.00 | 失败/超时免费；空搜索计 1 次 |
| 获取单篇笔记正文、图片、标签与互动数 | [`xiaohongshu.notes.get`](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.03（自动选择备用线路时 $0.07 / $0.10）** | 1,000 次基础调用 $30.00 | 失败/超时/404 全部免费 |
| 分页获取笔记评论（含点赞与回复数） | [`xiaohongshu.notes.comments.list`](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.03（自动选择备用线路时 $0.07 / $0.10）** | 1,000 次基础调用 $30.00 | 失败/超时/404 全部免费 |
| 获取博主公开笔记列表 | [`xiaohongshu.users.notes.list`](https://feedmcp.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.03** | 1,000 次基础调用 $30.00 | 失败/超时/404 全部免费 |
| 蒲公英按类目/关键词筛选商业达人 | [`xiaohongshu.pgy.creators.search`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.06** | 1,000 次基础调用 $60.00 | 失败/超时免费；空搜索计 1 次 |
| 查蒲公英达人图文/视频报价与核心表现 | [`xiaohongshu.pgy.creators.get`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.06** | 1,000 次基础调用 $60.00 | 失败/超时/404 全部免费 |

## 3 行代码或 MCP 直接调用

注册即送 **$0.10 免费试用额度**（免绑卡，[获取 API Key](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)），也可以直接在 Claude、ChatGPT、Cursor 或 Codex 里连接远程 MCP `https://api.feedmcp.com/mcp`（支持 OAuth 2.1 免 Key 登录）。所有接口均支持 `X-Max-Price` 单次限价、24 小时 `Idempotency-Key` 防重扣和单 Key 预算上限。

### cURL

```bash
curl "https://api.feedmcp.com/v1/xiaohongshu/notes/comments/list?id=69edd938000000001b0222be" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.03"
```

### 在 AI（MCP）里直接问

> 在小红书搜索「便携咖啡机」高赞笔记，挑互动最高的 2 篇拉取评论并提炼出买家最常吐槽的 5 个缺点

## 为什么用 FeedMCP 替代自建或高门槛官方 API

- **失败、超时、404 全部不收费**：不像部分第三方 API 在平台失败或超时后照常扣费，FeedMCP 每次返回都标明 `charged` 字段。
- **无月费、余额永不过期**：按次付费，无需 $200/月固定订阅或企业年框合同，注册即送 $0.10 试用。
- **21 个平台同一套 JSON 结构**：一次接入同时覆盖海内外社媒、广告库与字幕，极省大模型上下文 Token。
- **三层防刷爆护栏**：单 Key 花费上限 + `X-Max-Price` 单次封顶 + 24 小时 `Idempotency-Key` 幂等重放免费。

## 常见问题

### 小红书有官方公开笔记搜索 API 吗？

没有。小红书官方开放平台仅面向认证商家店铺 ERP 和自有聚光广告投放，不向普通开发者提供全网公开笔记搜索或评论接口。

### 通过 FeedMCP 调小红书笔记详情、评论和搜索分别多少钱？

笔记详情、评论、二级回复、博主资料与博主笔记列表均为 **$0.03/次**（笔记详情主线路失败、改走备用线路时 $0.10）；笔记搜索（含多上游自动切换兜底）和 15 个蒲公英达人/关键词商业接口为 **$0.04/次**，无月费、失败不收费。

### 为什么小红书笔记搜索是 $0.04/次，而详情和评论是 $0.03/次？

小红书搜索反爬最严，FeedMCP 为 `xiaohongshu.notes.search` 配置了多上游自动兜底切换机制，在主源偶发抖动时无缝切换高稳定性备用源，且任何失败/超时都不向用户扣费。

### 使用 FeedMCP 调小红书需要扫码、Cookie 或担心 461 封号吗？

完全不需要。所有调用不经过你的个人小红书账号，也无需自行处理 `xsec_token` 和 461 滑块。

## 官方参考来源

本页关于小红书官方规则的说明核对于 2026-12-22，原始文档见：

- [小红书电商开放平台官网](https://open.xiaohongshu.com/)
- [小红书聚光商业开放平台](https://ad-market.xiaohongshu.com/)
- [小红书蒲公英商业合作平台](https://pgy.xiaohongshu.com/)

## 更多关于 小红书

- [小红书全部 22 个接口与文档](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [小红书 MCP 接入指南](https://feedmcp.com/zh/mcp/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [小红书数据方案对比（官方 vs 爬虫 vs SaaS）](https://feedmcp.com/zh/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [小红书 461 报错与 xsec_token 解决方案](https://feedmcp.com/zh/answers/xiaohongshu-error-461-xsec-token/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

## 其他平台官方 API 价格与限制

- [YouTube 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [TikTok 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Instagram 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [X（Twitter） 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Reddit 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Telegram 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [微信公众号 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

---

网页版: https://feedmcp.com/zh/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing
