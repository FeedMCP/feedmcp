---
title: "Ahrefs 数据 API（第三方）：域名评分 DR、外链、关键词难度 KD | FeedMCP"
description: "第三方 Ahrefs 数据 API：传域名查 DR、自然流量、外链数和前 20 条外链，传关键词查难度 KD、搜索量、每次点击的广告价和相关词，覆盖 94 个国家。不需要 Ahrefs 账号，按次付费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/ahrefs/"
---
[数据接口](../apis.md) / Ahrefs


# Ahrefs 数据 API：DR、外链和关键词难度

传一个域名，拿到 Ahrefs 的域名评分 DR、每月自然流量、外链数和来源网站数，以及前 20 条外链；传一个关键词，拿到难度 KD、搜索量和每次点击的广告价，还有相关词和问句。按次付费，不用买 Ahrefs 的套餐。每次 **$0.0086 起**，按次付费，**失败不收费**。

## 4 个接口

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Ahrefs 网站概况](https://feedmcp.com/zh/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个网站的 Ahrefs 数据：域名评分 DR、每月自然流量、这些流量值多少广告费、外链数和有多少个网站链接过来 | $0.0116 |
| [Ahrefs 外链](https://feedmcp.com/zh/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 链接到一个网站的前 20 条外链：来源网页和标题、指向哪个网页、链接文字，以及来源网站的 DR | $0.0233 |
| [Ahrefs 关键词难度](https://feedmcp.com/zh/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个关键词在 Ahrefs 上的难度 KD（0–100）、月搜索量、每次点击的广告价，以及排到前 10 大约要多少个网站链接过来 | $0.0124 |
| [Ahrefs 关键词建议](https://feedmcp.com/zh/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 从一个词出发，拿到 Ahrefs 给的最多 20 个相关词和 20 个问句，每个带搜索量区间和难度档 | $0.0086 |

## 怎么调用

```bash
curl -G "https://api.feedmcp.com/v1/ahrefs/domains/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "domain=nike.com"
```

返回哪些字段见[接口页](https://feedmcp.com/zh/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Ahrefs MCP 专属接入页](https://feedmcp.com/zh/mcp/ahrefs/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「查一下这 10 个网站的 DR 和外链数，按 DR 从高到低排（给域名）」
- 「谁给 allbirds.com 做了外链？列出来源网站、DR 和链接文字」
- 「「standing desk」在美国的难度是多少，大约要多少外链才能排到前 10？」
- 「从「running shoes」出发，挑难度低、搜索量 1,000 以上的词」

## 常见问题

### 多少钱一次？

每次 $0.0086 起，每个接口的价格见上表。参数错误、平台出错、超时都不收费。「Ahrefs 外链」「Ahrefs 关键词难度」「Ahrefs 关键词建议」查了没有数据也算一次，照常收费。新用户注册送试用额度，不用绑卡。

### 需要 Ahrefs 账号吗？

不需要。有 FeedMCP 的 API Key 就能查。

### 这些数字会变吗？

会。DR 和难度是 Ahrefs 自己的评分，流量和搜索量是它的估算，都会随它更新。关键词的返回里有 `updated_at`，写着什么时候更新的。

### 能拿到全部外链吗？

这里只有前 20 条。要更多，用[外链明细](https://feedmcp.com/zh/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)，一次最多 100 个来源网站。

### 超时时间设多久？

60 秒。多数几秒到二十秒返回，少数要更久。

---

网页版: https://feedmcp.com/zh/apis/ahrefs/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/ahrefs/](https://feedmcp.com/zh/apis/ahrefs/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
