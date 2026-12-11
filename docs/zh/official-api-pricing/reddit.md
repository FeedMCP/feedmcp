---
title: "Reddit 官方 API 收费吗（2026）？100 QPM 免费条件、$0.24/千次商业规则与限制解析 | FeedMCP"
description: "2026 年 Reddit Data API 费用与准入规则：仅核准的非商业项目免费（100 QPM），商业用途参考 $0.24/千次但无自助付费、需单独签企业合同且公开 API 申请已收紧；对比 FeedMCP 免审核 $0.004/次方案。"
canonical: "https://feedmcp.com/zh/official-api-pricing/reddit/"
---
[官方 API 价格与限制](../official-api-pricing.md) / Reddit


# Reddit 官方 API 收费吗（2026）？100 QPM 免费条件、$0.24/千次商业规则与限制解析

**Reddit 官方 Data API 仅对经审核批准的非商业用途免费（每 OAuth 客户端每分钟 100 次查询，10 分钟窗口均值）**；商业用途虽曾公布 **$0.24 / 千次调用** 的基准费率（对应大额商业起订），但**没有自助付费开通入口**，必须与 Reddit 单独谈企业协议，且 Reddit 已大幅收紧乃至停止普通公开 API 新申请、严禁未经授权的商业与 AI 数据抓取。使用 **FeedMCP** 无需申请 Reddit OAuth 审核或企业合同：Reddit 全站搜索、版块帖子、帖子详情、评论树与版块资料均为 **$0.004/次**，Reddit 视频字幕 **$0.006/次**；注册送 $0.10 试用额度（可调 25 次），失败不收费。

核对日期：2026-12-11 · FeedMCP 实时价格来自 [prices.json](https://feedmcp.com/prices.json)

## Reddit官方 API 怎么收费？配额与门槛一览

Reddit 自 2023 年改制并持续收紧公开数据通道后，官方 Data API 的费用与准入规则分为非商业与商业两套体系：

| 官方档位 / 通道 | 费用 | 限流与配额 | 准入条件与限制 |
| --- | --- | --- | --- |
| 非商业 Data API（个人/版主工具） | $0（免费） | **100 QPM / OAuth 客户端**（10 分钟滑动均值） | 必须符合非商业政策并通过审批；严禁任何商业变现、SaaS 或未经授权的 AI 采集 |
| 商业 Data API / 企业数据授权 | 历史参考 **$0.24 / 千次调用**，现行报价按合同 | 按合同约定 | **无自助信用卡开通**；必须联系商务团队审核签约，实际落地常对应高额年框 |
| Reddit Developer Platform（Devvit） | $0（站内扩展） | 运行在 Reddit 托管环境内 | 面向 Subreddit 站内交互/版主插件，不适用于外部独立数据管道或外部 AI Agent |

## 什么时候用官方 API 就够了

- 你在为自己管理的 Subreddit 开发完全免费的开源版主自动化工具或 Devvit 站内插件。
- 你是大型机构且有百万级以上预算，需要和 Reddit 直接签署官方企业数据授权协议（如模型训练或大规模商业火管流）。

## 官方 API 在哪里会卡住或够不着

- **中小商业团队卡在「免费不能用、企业签不起」的夹缝里**：只要你的产品收费、服务客户或接在商业 AI 工作流里，就不能用免费档，但 Reddit 又没有自助按量充值入口。
- **新公开 API 申请持续收紧**：大量开发者反馈新创建 OAuth 应用申请公开读权限被拒或长期无响应，很难快速上线原型。
- **递归抓评论树与视频字幕麻烦**：拉取深层评论往往要拆多轮 `morechildren` 请求，且不含 Reddit 视频逐字稿提取。

## 同样需求在 FeedMCP 上的实时单价

FeedMCP 提供 6 个 Reddit 公开数据接口，按次付费、免审批、支持远程 MCP，失败/超时/404 全部免费：

| 你的需求 | FeedMCP 接口 | 单价 | 千条 / 常见任务估算 | 失败与空结果规则 |
| --- | --- | --- | --- | --- |
| 按关键词全站搜帖子（支持排序与时间范围） | [`reddit.posts.search`](https://feedmcp.com/zh/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.004** | 约 40 页 ≈ $0.16 / 千条帖子 | 失败/超时免费；空搜索计 1 次 |
| 拉取指定 Subreddit 热门/最新帖子 | [`reddit.subreddits.posts.list`](https://feedmcp.com/zh/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.004** | 约 40 页 ≈ $0.16 / 千条帖子 | 失败/超时/404 全部免费 |
| 拉取帖子下方评论列表 | [`reddit.posts.comments.list`](https://feedmcp.com/zh/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.004** | $0.004 / 页 | 失败/超时/404 全部免费 |
| 获取单篇帖子正文、分数与元数据 | [`reddit.posts.get`](https://feedmcp.com/zh/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.004** | 1,000 篇帖子 = $4.00 | 失败/超时/404 全部免费 |
| 获取 Subreddit 简介与订阅人数 | [`reddit.subreddits.get`](https://feedmcp.com/zh/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.004** | 1,000 个版块 = $4.00 | 失败/超时/404 全部免费 |
| 提取 Reddit 视频帖子逐字稿 | [`reddit.posts.transcript.get`](https://feedmcp.com/zh/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing) | **$0.006** | 1,000 条视频 = $6.00（无字幕免费） | 失败/超时/404 全部免费 |

## 3 行代码或 MCP 直接调用

注册即送 **$0.10 免费试用额度**（免绑卡，[获取 API Key](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)），也可以直接在 Claude、ChatGPT、Cursor 或 Codex 里连接远程 MCP `https://api.feedmcp.com/mcp`（支持 OAuth 2.1 免 Key 登录）。所有接口均支持 `X-Max-Price` 单次限价、24 小时 `Idempotency-Key` 防重扣和单 Key 预算上限。

### cURL

```bash
curl "https://api.feedmcp.com/v1/reddit/subreddits/posts/list?id=camping&sort=top&time=week" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.004"
```

### 在 AI（MCP）里直接问

> 拉取 r/SaaS 和 r/entrepreneur 本周最热的 10 篇帖子，并挑讨论最激烈的一篇抓评论总结用户痛点

## 为什么用 FeedMCP 替代自建或高门槛官方 API

- **失败、超时、404 全部不收费**：不像部分第三方 API 在平台失败或超时后照常扣费，FeedMCP 每次返回都标明 `charged` 字段。
- **无月费、余额永不过期**：按次付费，无需 $200/月固定订阅或企业年框合同，注册即送 $0.10 试用。
- **21 个平台同一套 JSON 结构**：一次接入同时覆盖海内外社媒、广告库与字幕，极省大模型上下文 Token。
- **三层防刷爆护栏**：单 Key 花费上限 + `X-Max-Price` 单次封顶 + 24 小时 `Idempotency-Key` 幂等重放免费。

## 常见问题

### 2026 年 Reddit 官方 API 还免费吗？

只对经预审批准的非商业用途免费（100 QPM）；商业用途、付费产品和未授权 AI 应用均不可使用免费档，且 Reddit 已大幅收紧公开 API 新申请。

### Reddit 的 $0.24 / 千次调用可以直接刷卡开通吗？

不可以。$0.24/千次是 Reddit 公布的商业定价基准，没有自助结账页面，必须联系 Reddit 商务审批签约（通常伴随较高企业起订量）。

### 独立开发者或 AI Agent 怎么按量读 Reddit 帖子和评论？

可以使用 FeedMCP 的 6 个 Reddit 公开只读接口：搜索、版块帖子、详情与评论全部 $0.004/次，无月费、无需 Reddit OAuth 审批，注册送 $0.10 可立即调 25 次。

### 通过 FeedMCP 调 Reddit，帖子被删或超时会扣费吗？

不会。404/已删除帖子、超时或上游异常均返回 `charged: false`，不扣费。

## 官方参考来源

本页关于Reddit官方规则的说明核对于 2026-12-11，原始文档见：

- [Reddit 官方帮助中心：Data API Wiki](https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki)
- [Reddit Data API 服务条款](https://www.reddit.com/wiki/api-terms/)
- [Reddit 开发者平台（Devvit）](https://developers.reddit.com/)

## 更多关于 Reddit

- [Reddit 全部 6 个接口与文档](https://feedmcp.com/zh/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Reddit MCP 接入指南](https://feedmcp.com/zh/mcp/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [全网关键词搜索与舆情监测 API](https://feedmcp.com/zh/roles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

## 其他平台官方 API 价格与限制

- [YouTube 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [TikTok 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Instagram 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [X（Twitter） 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [Telegram 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [微信公众号 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)
- [小红书 官方 API 收费与限制](https://feedmcp.com/zh/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing)

---

网页版: https://feedmcp.com/zh/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-official-api-pricing
