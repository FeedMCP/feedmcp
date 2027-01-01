---
title: "SEO 数据 API：网站排名词、关键词差距、外链查询和批量搜索量 | FeedMCP"
description: "一组 SEO 数据 API：网站排名的关键词、流量最多的网页、搜索竞争对手、和竞品的关键词差距、外链明细、来源网站和锚文本，以及批量查搜索量、难度、长尾词和 AI 提问量，覆盖 94 个国家。不用包月，按次付费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/seo/"
---
[数据接口](../apis.md) / SEO 关键词和外链


# SEO 数据 API：排名词、关键词差距、外链和批量关键词

传一个域名，查它在 Google 上有哪些词有排名、哪些网页带来流量、和谁抢同一批词、比竞品少了哪些词，以及谁链接过来；传一批关键词，一次拿到最多 100 个词的搜索量、难度和出价，或者大家每月向 AI 问它们多少次。每次 **$0.0465 起**，按次付费，**失败不收费**。

## 10 个接口

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [网站排名的关键词](https://feedmcp.com/zh/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个网站在 Google 上有排名的关键词，带来流量最多的在前：排第几、排名的网页、大约带来多少流量、搜索量、难度、每次点击的广告价和搜索意图，可选国家，每页 100 个，可往后翻页 | $0.1008 |
| [网站流量最多的网页](https://feedmcp.com/zh/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个网站里哪些网页从 Google 拿到流量：排名词最多的 100 个网页，每个带每月大约的流量、值多少广告费、有多少个词排在前 3 和前 10，以及排名新增、上升、下降的词数，可选国家 | $0.0698 |
| [网站的搜索竞争对手](https://feedmcp.com/zh/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 和一个网站在 Google 上抢同一批关键词的网站，最多 50 个：共同的关键词数、平均排名、一共有多少个排名词、每月大约的流量和值多少广告费，可选国家 | $0.0465 |
| [和竞品的关键词差距](https://feedmcp.com/zh/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 拿你的网站和一个竞品比：竞品有排名而你没有的词，或者两边都有排名的词，最多 100 个，给竞品带来流量最多的在前，每个带搜索量、难度、每次点击的广告价、搜索意图和两边各排第几 | $0.0543 |
| [外链明细](https://feedmcp.com/zh/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 谁链接到一个网站或一个网页：最多 100 个来源网站，每个列一条链接，带来源网页、链接文字、是不是 dofollow、第一次和最近一次发现的时间、来源网站有多强和垃圾分 | $0.0775 |
| [链接过来的网站](https://feedmcp.com/zh/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 有哪些网站链接到一个网站：最强的 100 个，每个带链接数、有多少个网页链接过来、多少是 nofollow、垃圾分和第一次发现的时间 | $0.062 |
| [外链锚文本](https://feedmcp.com/zh/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 别人链接到一个网站时用的是什么文字：最多 100 种，每种带链接数、有多少个网站在用、多少是 nofollow、垃圾分和第一次发现的时间 | $0.062 |
| [关键词搜索量和难度（批量）](https://feedmcp.com/zh/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一次查最多 100 个关键词：月搜索量、难度（0–100）、每次点击的广告价、广告竞争度、出价区间、搜索意图和最近 12 个月每月的搜索量，可选国家。查一个词和查 100 个词一个价 | $0.0698 |
| [长尾关键词](https://feedmcp.com/zh/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 从一个词出发，拿到最多 100 个包含它的搜索词，搜得最多的在前，每个带月搜索量、难度、每次点击的广告价、搜索意图和最近 12 个月的搜索量，可选国家 | $0.0698 |
| [AI 提问量](https://feedmcp.com/zh/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 美国用户每月大约有多少次向 AI 助手问到这些关键词，一次最多 100 个，带最近 12 个月每月的数字，用来挑 GEO 要做的词。数字是估算 | $0.0558 |

## 怎么调用

```bash
curl -G "https://api.feedmcp.com/v1/seo/domains/keywords/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "domain=nike.com"
```

返回哪些字段见[接口页](https://feedmcp.com/zh/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [SEO 关键词和外链 MCP 专属接入页](https://feedmcp.com/zh/mcp/seo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「这个竞品在美国靠哪些关键词拿流量？列出前 100 个，标出难度低于 30 的（给域名）」
- 「我的网站和这个竞品比，缺了哪些词？挑 20 个最值得写的（给两个域名）」
- 「谁给这个网站做了外链？把垃圾分高的挑出来」
- 「把这 100 个关键词的搜索量、难度和点击价查出来，按主题分组」
- 「这些词里，大家问 AI 最多的是哪几个？」

## 常见问题

### 多少钱一次？

每次 $0.0465 起，每个接口的价格见上表。参数错误、平台出错、超时都不收费。「网站排名的关键词」「网站流量最多的网页」「外链明细」「关键词搜索量和难度（批量）」「长尾关键词」「AI 提问量」查了没有数据也算一次，照常收费。新用户注册送试用额度，不用绑卡。

### 需要买 SEO 工具的套餐吗？

不需要。按次付费，有 FeedMCP 的 API Key 就能查。

### 需要证明网站是我的吗？

不需要，竞品的网站也能查。

### 子域名能单独查吗？

不能，传主域名，子域名的数据会算在一起。只想看某一页的外链，把网址传给外链明细的 `url`。

### 数据多久更新一次？

关键词的数字带 `updated_at`，外链带第一次和最近一次发现的时间。多数关键词一两个月内更新过。

### 超时时间设多久？

60 秒。多数几秒到二十秒返回，少数要更久。

---

网页版: https://feedmcp.com/zh/apis/seo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/seo/](https://feedmcp.com/zh/apis/seo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
