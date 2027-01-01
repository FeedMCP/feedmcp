---
title: "网站流量和 SEO 调研 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「网站流量和 SEO 调研」Agent Skill：用户想知道一个网站在 Google 上排第几、有多少访问量、靠哪些关键词、谁给它做了外链、竞品和访问者是谁，该做哪些关键词，或者一个网页的 SEO 和打开速度要改哪里时，让 Claude、Codex、Cursor 等 AI 按步骤调用 30 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/seo-website-research/"
---
# 网站流量和 SEO 调研（Agent Skill）

FeedMCP 的「网站流量和 SEO 调研」Agent Skill：用户想知道一个网站在 Google 上排第几、有多少访问量、靠哪些关键词、谁给它做了外链、竞品和访问者是谁，该做哪些关键词，或者一个网页的 SEO 和打开速度要改哪里时，让 Claude、Codex、Cursor 等 AI 按步骤调用 30 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 这几个竞品网站每月有多少访问，靠哪些关键词拿流量？
- 围绕这个产品挖 50 个长尾关键词，标出搜索量和难度
- 我的网站在这几个词上排第几？再检查一下首页的 SEO

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`google_search.results.search`](https://feedmcp.com/zh/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google 搜索结果 | $0.003 |
| [`google_search.keywords.related.list`](https://feedmcp.com/zh/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google 相关问题和相关搜索 | $0.003 |
| [`google_search.keywords.volume.list`](https://feedmcp.com/zh/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google 关键词搜索量（批量） | $0.2511 |
| [`similarweb.sites.get`](https://feedmcp.com/zh/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Similarweb 网站流量 | $0.006 |
| [`similarweb.sites.similar.list`](https://feedmcp.com/zh/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Similarweb 同类网站 | $0.003 |
| [`similarweb.sites.audience.get`](https://feedmcp.com/zh/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Similarweb 网站受众 | $0.006 |
| [`google_trends.keywords.history.get`](https://feedmcp.com/zh/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google 趋势走势 | $0.0062 |
| [`google_trends.keywords.compare.list`](https://feedmcp.com/zh/apis/google_trends/keywords/compare/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google 趋势对比 | $0.0062 |
| [`google_trends.suggestions.list`](https://feedmcp.com/zh/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google 搜索联想词 | $0.003 |
| [`google_trends.trending.list`](https://feedmcp.com/zh/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google 热搜榜 | $0.003 |
| [`google_trends.keywords.regions.list`](https://feedmcp.com/zh/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google 趋势分地区热度 | $0.003 |
| [`google_trends.keywords.related.list`](https://feedmcp.com/zh/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google 趋势相关词 | $0.003 |
| [`ahrefs.domains.get`](https://feedmcp.com/zh/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Ahrefs 网站概况 | $0.0116 |
| [`ahrefs.domains.backlinks.list`](https://feedmcp.com/zh/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Ahrefs 外链 | $0.0233 |
| [`ahrefs.keywords.get`](https://feedmcp.com/zh/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Ahrefs 关键词难度 | $0.0124 |
| [`ahrefs.keywords.related.list`](https://feedmcp.com/zh/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Ahrefs 关键词建议 | $0.0086 |
| [`semrush.domains.get`](https://feedmcp.com/zh/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Semrush 网站概况 | $0.0124 |
| [`semrush.keywords.get`](https://feedmcp.com/zh/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Semrush 关键词数据 | $0.0124 |
| [`seo.domains.keywords.list`](https://feedmcp.com/zh/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 网站排名的关键词 | $0.1008 |
| [`seo.domains.pages.list`](https://feedmcp.com/zh/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 网站流量最多的网页 | $0.0698 |
| [`seo.domains.competitors.list`](https://feedmcp.com/zh/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 网站的搜索竞争对手 | $0.0465 |
| [`seo.domains.keyword_gap.list`](https://feedmcp.com/zh/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 和竞品的关键词差距 | $0.0543 |
| [`seo.domains.backlinks.list`](https://feedmcp.com/zh/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 外链明细 | $0.0775 |
| [`seo.domains.referring_domains.list`](https://feedmcp.com/zh/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 链接过来的网站 | $0.062 |
| [`seo.domains.anchors.list`](https://feedmcp.com/zh/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 外链锚文本 | $0.062 |
| [`seo.keywords.metrics.list`](https://feedmcp.com/zh/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 关键词搜索量和难度（批量） | $0.0698 |
| [`seo.keywords.suggestions.list`](https://feedmcp.com/zh/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 长尾关键词 | $0.0698 |
| [`seo.keywords.ai_volume.list`](https://feedmcp.com/zh/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | AI 提问量 | $0.0558 |
| [`web.pages.audit.get`](https://feedmcp.com/zh/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 网页 SEO 体检 | $0.003 |
| [`web.pages.speed.get`](https://feedmcp.com/zh/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 网页测速 | $0.0155 |

## 做法

1. 先定好要查的网站、关键词或网页，开始前告诉用户总价：次数 × 单价。`seo.*` 的接口比别的贵，有的查不到数据也收费，先用 `describe` 看清楚，从便宜的开始。
2. 查流量：每个域名调一次 `similarweb.sites.get`。想快速看一个网站的 SEO，调 `semrush.domains.get`，还会列出带来最多流量的 10 个词。Similarweb、Semrush、Ahrefs 各算各的，不要放在一起比。
3. 查排名：`google_search.results.search` 的 `pages` 传 3，一次拿到前 30 名，在里面找域名。要看一个网站所有有排名的词，调 `seo.domains.keywords.list`；要看竞品有而用户没有的词，调 `seo.domains.keyword_gap.list`。
4. 挖关键词：从 `google_trends.suggestions.list` 和 `google_search.keywords.related.list` 开始，再把整批词一次传给 `seo.keywords.metrics.list` 查搜索量和难度，100 个词以内一个价。看淡旺季用 `google_trends.keywords.history.get`，热度是 0–100 的相对值，不是搜索次数。
5. 查外链：前 20 条用 `ahrefs.domains.backlinks.list`；要更多、要看 dofollow 和垃圾分，用 `seo.domains.backlinks.list`，一次最多 100 个来源网站。
6. 查网页：先调 `web.pages.audit.get`，在意速度再调 `web.pages.speed.get`，它要一分钟多，凭 `task_id` 取结果。问题按轻重列出来，并写明怎么改。
7. 写明哪些数字是估算、来自哪里，以及是哪个国家、哪个月的。

## 安装

- SKILL.md：[/.well-known/agent-skills/seo-website-research/SKILL.md](https://feedmcp.com/.well-known/agent-skills/seo-website-research/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「网站流量和 SEO 调研」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/seo-website-research/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/seo-website-research/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/seo-website-research/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/seo-website-research/](https://feedmcp.com/zh/skills/seo-website-research/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
