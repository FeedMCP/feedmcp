---
title: "Google 搜索结果 API（SERP API）：查排名、相关问题和关键词搜索量 | FeedMCP"
description: "Google 搜索结果 API：按国家、语言、手机或电脑查自然排名，一次最多取前 30 名，可翻到第 100 名；还有「大家还问」、相关搜索和批量关键词搜索量。不需要 Google 账号，也不用处理验证码，按次付费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/google_search/"
---
[数据接口](../apis.md) / Google 搜索


# Google 搜索结果 API：排名、相关问题和搜索量

传一个关键词，拿到它在 Google 上的自然搜索结果：排第几、标题、网址和摘要，可以指定国家、语言、手机或电脑，也能看「大家还问」的问题和相关搜索，或者一次查最多 1,000 个词的搜索量。用来查排名、盯竞品、找选题。每次 **$0.003 起**，按次付费，**失败不收费**。

## 3 个接口

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Google 搜索结果](https://feedmcp.com/zh/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个关键词在 Google 上的自然搜索结果：排第几、标题、网址、摘要、网站名和日期，可选国家、语言、手机或电脑、最近多久，一次取 10 到 30 个，可往后翻到第 100 名，用来查排名、盯竞品 | $0.003 |
| [Google 相关问题和相关搜索](https://feedmcp.com/zh/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 搜一个词时，Google 结果页上的「大家还问」问题和底部的相关搜索，可选国家、语言和设备，用来写常见问题、找选题和长尾词 | $0.003 |
| [Google 关键词搜索量（批量）](https://feedmcp.com/zh/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一次查最多 1,000 个关键词在美国 Google 上的月搜索量，以及最近 12 个月每月的搜索量。一次一个价，词越多越划算；100 个以内用 seo.keywords.metrics.list 更便宜，还有难度和出价 | $0.2511 |

## 怎么调用

```bash
curl -G "https://api.feedmcp.com/v1/google_search/results/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "keyword=best running shoes"
```

返回哪些字段见[接口页](https://feedmcp.com/zh/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Google 搜索 MCP 专属接入页](https://feedmcp.com/zh/mcp/google_search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「查一下 running shoes 在美国 Google 上的前 30 名，列出网站和标题」
- 「我的网站在「wireless earbuds」这个词上，美国、英国和德国各排第几？（给域名）」
- 「围绕「robot vacuum」把大家常问的问题列出来，写成一份常见问题提纲」
- 「过去一周 Google 上有哪些新网页提到了这个品牌？」

## 常见问题

### 多少钱一次？

每次 $0.003 起，每个接口的价格见上表。参数错误、平台出错、超时都不收费。「Google 关键词搜索量（批量）」查了没有数据也算一次，照常收费。新用户注册送试用额度，不用绑卡。

### 需要 Google 账号或 API Key 吗？

不需要。有 FeedMCP 的 API Key 就能查。

### 能查第几名？

第一次最多取前 30 名，价钱和取 10 名一样；之后一页约 10 个，最多翻到第 100 名左右。

### 广告、地图和 AI 概览也有吗？

没有，只给自然结果。要看 AI 概览怎么回答、引用了谁，用 [AI 回答接口](https://feedmcp.com/zh/apis/ai_answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)里的 Google AI 概览。

### 超时时间设多久？

60 秒。多数几秒到二十秒返回，少数要更久。

---

网页版: https://feedmcp.com/zh/apis/google_search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/google_search/](https://feedmcp.com/zh/apis/google_search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
