---
title: "免登录纯公开数据合规说明：为什么 FeedMCP 不要求平台账号与 Cookie | FeedMCP"
description: "FeedMCP 只读取公开可见社媒与广告库数据：零 LinkedIn/X/Instagram/TikTok 登录、零 Cookie、零浏览器插件，支持商业 SaaS 与 AI Agent 合规集成，失败不收费。"
canonical: "https://feedmcp.com/zh/public-data-compliance/"
---
# 免登录纯公开数据合规说明

欧美与出海企业、SaaS 开发者和 AI Agent 团队在接入社媒数据时最关心三个问题：**会不会封我的 LinkedIn / X / Instagram 账号？能不能用于商业产品？会不会踩隐私红线？** FeedMCP 从架构第一天起就设定了不可突破的边界——**只读取公开可见数据，永不要求用户提供任何社媒平台登录态、密码或 Cookie。**

## 架构边界：我们做什么 vs 绝不做什么

| 维度 | FeedMCP 支持（纯公开数据） | FeedMCP 绝不做 |
| --- | --- | --- |
| 账号与认证 | 全云端托管读取公开页与公开广告库；只需 FeedMCP API Key 或 OAuth 2.1 | 绝不索取 LinkedIn / X / IG / TikTok 账号密码、Cookie 或扫码登录 |
| 数据范围 | 公开帖子、公开主页、公开评论与回复、视频字幕、公开广告库（Meta/Google/LinkedIn/TikTok EU） | 私密账号、需登录后可见内容、私信（DM）、付费墙内容 |
| 个人隐私与联系方式 | 品牌与公开创作者的公开互动指标与内容分析 | 绝不提供手机号、个人邮箱、住址、「找人」或开盒数据 |
| 写操作与风控 | 100% 只读分析接口，零模拟发帖、点赞或关注 | 刷量、刷粉、批量私信、自动化养号或搬运内容 |

## 主流平台透明说明（免登录边界）

| 平台 | 公开数据范围与实现透明度 |
| --- | --- |
| LinkedIn | 公开公司主页、公司动态、公开个人资料、LinkedIn Ad Library 与视频字幕；关键词搜帖基于公开搜索引擎索引，全程 **免 LinkedIn 登录**（详见[LinkedIn 接口](https://feedmcp.com/zh/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)）。 |
| Instagram | 公开 Reels 搜索、话题帖子、公开账号资料、评论/回复与 2 分钟内 Reels AI 转写；**无需目标创作者 OAuth 授权**或个人 IG 登录（详见[Instagram 接口](https://feedmcp.com/zh/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)）。 |
| TikTok | 地区视频搜索、热搜、达人作品、评论/回复、字幕、TikTok Shop 商品与公开买家评价及欧洲广告库；**允许商业 SaaS 与营销分析使用**（详见[TikTok 接口](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)）。 |
| YouTube | 公开视频搜索（无官方每天 100 次搜索配额墙）、频道视频、公开评论/嵌套回复与带时间戳字幕（详见[YouTube 接口](https://feedmcp.com/zh/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)）。 |
| X (Twitter) & Reddit | 公开推文搜索、对话串、引用、List、Community、X Articles，以及 Reddit 全站搜索、Subreddit `hot`/`rising` 与公开评论，全程免平台登录（详见 [X 接口](https://feedmcp.com/zh/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)、[Reddit 接口](https://feedmcp.com/zh/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)）。 |
| 四大公开广告库 | Meta Ad Library（含视频广告转写）、Google Ads Transparency Center、LinkedIn Ad Library、TikTok 欧洲广告库均基于各平台面向公众开放的广告透明度入口。 |

## 商业使用、留存与安全控制

- **商业使用条款明确**：市场研究、竞品洞察、广告创意分析与商业 SaaS / AI Agent 集成均在[服务条款](https://feedmcp.com/zh/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)与[可接受使用政策](https://feedmcp.com/zh/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)允许范围内。
- **不长期留存业务正文**：仅保留 24 小时临时结果以支持免费 `Idempotency-Key` 重试，不转售、不用于广告（详见[隐私政策](https://feedmcp.com/zh/privacy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)）。
- **AI Agent 控费护栏**：支持 OAuth 2.1 免 Key 接入、单 Key 花费上限、`X-Max-Price` 单次限价与失败调用 `$0.00`（详见[运行状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)与[MCP 架构参考](https://feedmcp.com/zh/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)）。

## 常见问题

### FeedMCP 需要我的 LinkedIn、X、Instagram 或 TikTok 登录态与 Cookie 吗？

不需要。FeedMCP 所有 194 个接口均在云端只读取公开可见数据，绝不要求你提供任何社媒平台账号密码、浏览器 Cookie 或本地无头浏览器，因此不会给你的个人或企业社媒账号带来封号风险。

### 可以把 FeedMCP 获取的数据用于商业 SaaS、营销分析或 AI Agent 吗？

可以。只要遵守[服务条款](https://feedmcp.com/zh/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)和[可接受使用政策](https://feedmcp.com/zh/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)，市场研究、竞品监控、广告素材洞察、社媒舆情分析、内容策划以及自建商业 SaaS / AI Agent 内部调用都是允许的。

### 为什么 FeedMCP 不抓取需要登录才能看到的页面或个人联系方式？

绕过登录墙抓取私密内容、私信、手机号或邮箱会带来严重的账号封禁与隐私合规风险。坚持只做公开可见内容（如公开主页、公开帖子与评论、公开广告库与视频字幕），既保护用户账号安全，也能让企业法务和安全团队更容易通过评估。

### FeedMCP 的 LinkedIn 关键词搜帖在免登录前提下是如何工作的？

公开公司主页、公司动态、公开个人主页与 LinkedIn 广告库直接读取公开接口；LinkedIn 关键词搜帖（`/v1/linkedin/posts/search`）则通过搜索引擎公开索引检索已公开收录的 LinkedIn 帖子，确保全程免登录、零账号依赖。

### FeedMCP 会长期存储我通过 API 或 MCP 抓回来的业务数据吗？

不会。除为了支持 24 小时幂等重试而临时缓存 24 小时外，我们不保存你取回的业务正文，也不会将其出售或用于广告投放（见[隐私政策](https://feedmcp.com/zh/privacy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)）。

---

网页版: https://feedmcp.com/zh/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site

---

> 在线文档：[https://feedmcp.com/zh/public-data-compliance/](https://feedmcp.com/zh/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
