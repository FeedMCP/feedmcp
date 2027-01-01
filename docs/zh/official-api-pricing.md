---
title: "2026 主流社媒官方 API 收费标准、免费配额与限制总览（8 大平台对比） | FeedMCP"
description: "一站查清 YouTube、TikTok、Instagram、X（Twitter）、Reddit、Telegram、微信公众号与小红书官方 API 是否免费、配额上限、审核门槛，以及 FeedMCP 无月费按次单价对比。"
canonical: "https://feedmcp.com/zh/official-api-pricing/"
---
# 2026 主流社媒官方 API 收费标准、免费配额与限制总览（8 大平台对比）

很多社媒官方 API 表面上写着「免费」，真正写代码或接 AI Agent 时才发现卡在配额、审核、专业号或商业禁令上；另一些平台（如 X 与 Reddit）则把公开读取门槛推到了高昂单价或企业合同。本栏目汇总了 **8 个主流海内外平台的 2026 官方 API 真实费用、免费配额、核心卡点**，并与 FeedMCP 实时按次单价逐项对照。

核对日期：2027-01-01 · 所有 FeedMCP 价格均与 [prices.json](https://feedmcp.com/prices.json) 实时同步

## 8 大平台官方 API 费用与限制速查表

| 平台（查看详解） | 官方费用与免费额度 | 最大限制 / 卡点 | FeedMCP 起步价 | FeedMCP 接口数 |
| --- | --- | --- | --- | --- |
| [YouTube](https://feedmcp.com/zh/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 免费。每天默认可搜索 100 次、上传 100 次，其他接口共享 10,000 配额单位；下载字幕需编辑权限 | 超额需填表过合规审核；无法直接下载任意公开视频字幕 | **$0.003** | 8 |
| [TikTok](https://feedmcp.com/zh/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 免费，但 Display API 仅限已登录用户自身数据；Research API 仅对符合条件并获批的非商业研究开放 | 无面向商业团队的公开搜索/评论/商品官方接口；发帖需人工审核 | **$0.003** | 19 |
| [Instagram](https://feedmcp.com/zh/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 免费，但仅限专业号（Business/Creator）且需过 Meta App Review；适用应用级限流；每个专业账号 7 天限查 30 个标签 | 无法查个人公开号；无法拉取外部帖子评论列表；需绑定 Facebook Page 与商业验证 | **$0.003** | 9 |
| [X（Twitter）](https://feedmcp.com/zh/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 已取消常驻免费档与旧版 $200/$5,000 月费，改为按量买点数：读推文 $0.005/条（$5/千条）、读用户 $0.01/条（$10/千条） | 官方按条收费极贵：读 1,000 条推文 $5、1,000 个用户 $10；月上限 300 万读后需签企业合同 | **$0.0005** | 21 |
| [Reddit](https://feedmcp.com/zh/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 非商业需预审才免费（100 次/分钟）；商业历史参考价 $0.24/千次但无自助入口、须签企业合同，公开申请已大幅收紧 | 无自助商业付费入口；严禁未签约 AI/商业采集；传统公开 API 申请持续收紧 | **$0.006** | 6 |
| [Telegram](https://feedmcp.com/zh/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | Bot API 与 MTProto 免费（$0）；仅 Gateway 验证码 $0.01/条及 Bot 超 30 条/秒群发收 0.1 Stars/条 | Bot 无法读未加入的频道；MTProto 读历史需绑定真实手机号账号且有封号风控 | **$0.003** | 3 |
| [微信公众号](https://feedmcp.com/zh/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 接口调用免费（部分主体需支付公众号认证费），但严格仅限管理自有账号，严禁且无法读取他人文章、历史列表或阅读数 | 仅限自有认证号；无法查竞品公众号文章/阅读点赞/精选留言/主体；每日有 45009 频控 | **$0.03** | 11 |
| [小红书](https://feedmcp.com/zh/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 开放平台无调用费，但仅限认证商家/品牌/聚光广告主与蒲公英合作方；官方绝不提供全网公开笔记搜索或他人评论 API | 需企业资质、店铺/聚光消耗或代理商审批；无公开笔记搜索与竞品评论接口 | **$0.0086** | 25 |

## 按平台查看完整解析

- **[YouTube 官方 API 收费吗（2026）？10,000 配额、100 次搜索上限与字幕限制全解析](https://feedmcp.com/zh/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)** — 免费。每天默认可搜索 100 次、上传 100 次，其他接口共享 10,000 配额单位；下载字幕需编辑权限
- **[TikTok 官方 API 收费吗（2026）？Display、Research 与商业内容 API 门槛全解析](https://feedmcp.com/zh/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)** — 免费，但 Display API 仅限已登录用户自身数据；Research API 仅对符合条件并获批的非商业研究开放
- **[Instagram 官方 API 收费吗（2026）？Graph API 限流与 30 标签上限详解](https://feedmcp.com/zh/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)** — 免费，但仅限专业号（Business/Creator）且需过 Meta App Review；适用应用级限流；每个专业账号 7 天限查 30 个标签
- **[X（Twitter）官方 API 收费标准（2026）：按量单价 $0.005/条与旧套餐变动全解析](https://feedmcp.com/zh/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)** — 已取消常驻免费档与旧版 $200/$5,000 月费，改为按量买点数：读推文 $0.005/条（$5/千条）、读用户 $0.01/条（$10/千条）
- **[Reddit 官方 API 收费吗（2026）？100 QPM 免费条件、$0.24/千次商业规则与限制解析](https://feedmcp.com/zh/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)** — 非商业需预审才免费（100 次/分钟）；商业历史参考价 $0.24/千次但无自助入口、须签企业合同，公开申请已大幅收紧
- **[Telegram 官方 API 收费吗（2026）？Bot API、MTProto（api_id）与 Gateway 定价全解析](https://feedmcp.com/zh/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)** — Bot API 与 MTProto 免费（$0）；仅 Gateway 验证码 $0.01/条及 Bot 超 30 条/秒群发收 0.1 Stars/条
- **[微信公众号官方 API 收费吗（2026）？¥300 认证费、频控与外部文章/阅读数限制全解析](https://feedmcp.com/zh/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)** — 接口调用免费（部分主体需支付公众号认证费），但严格仅限管理自有账号，严禁且无法读取他人文章、历史列表或阅读数
- **[小红书官方 API 收费吗（2026）？开放平台、聚光与蒲公英准入门槛全解析](https://feedmcp.com/zh/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)** — 开放平台无调用费，但仅限认证商家/品牌/聚光广告主与蒲公英合作方；官方绝不提供全网公开笔记搜索或他人评论 API

## 常见问题

### 哪些社媒平台的官方 API 其实是免费的，但依然很难用来做公开数据采集？

YouTube、TikTok、Instagram、Telegram、微信公众号和小红书的官方接口大多不按次收美元，但各有硬限制：YouTube 每天默认限 100 页搜索且不能下他人字幕；TikTok Research API 禁止商业公司使用；Instagram 7 天限查 30 个标签且仅限专业号；微信公众号和小红书官方只管自己账号、完全不提供外部公开数据。

### 哪些主流平台在 2026 年已经取消免费读数据或明确按商业收费？

X（Twitter）已取消常驻免费档与旧版月费，改为预购点数按条收费（读推文 $0.005/条 = $5/千条、读用户 $0.01/条 = $10/千条）；Reddit 仅限预审非商业项目免费（100 QPM），商业用途需单独谈企业合同（$0.24/千次基准框架且无自助入口）。

### 通过 FeedMCP 统一调用这 8 个平台，计费规则和试用额度是什么？

FeedMCP 全部按次/按条付费、无月费、余额永不过期，单价从 $0.0005/条（X 引用/对话串）和 $0.003/次（YouTube、TikTok、X、Telegram）起；失败、超时和对象不存在全部不收费。新用户邮箱注册即送 $0.10 试用额度，无需绑卡。

相关页面：[FeedMCP 完整价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) · [方案横向对比](https://feedmcp.com/zh/compare/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) · [全部 45 个平台接口](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) · [MCP 远程服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

---

网页版: https://feedmcp.com/zh/official-api-pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site

---

> 在线文档：[https://feedmcp.com/zh/official-api-pricing/](https://feedmcp.com/zh/official-api-pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
