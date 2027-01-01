---
title: "Google 趋势 API（2026 第三方）：热度走势、热搜榜、分地区热度和相关词 | FeedMCP"
description: "第三方 Google 趋势 API：关键词从 2004 年至今的热度走势和多词对比，52 个国家和地区的热搜榜，各国、各州省的搜索热度，最常搜和涨得最快的相关词，以及网页、YouTube、购物搜索的联想词。按次付费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/google_trends/"
---
[数据接口](../apis.md) / Google 趋势


# Google 趋势 API：热度走势、热搜、相关词和联想词

查一个词从 2004 年到现在的热度走势，几个词放在一起比，一个词在哪些地方搜得最多、搜它的人还在搜什么，以及一个国家现在的 Google 热搜和搜索框里的联想词。用来看淡旺季、找选题、挖长尾词、判断一个产品在哪个国家有需求。每次 **$0.003 起**，按次付费，**失败不收费**。

## 6 个接口

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Google 趋势走势](https://feedmcp.com/zh/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个词的搜索热度怎么变：0–100 的走势，最近一小时到 2004 年至今都能看，可选国家，用来看淡旺季、判断一个词是在涨还是在跌 | $0.0062 |
| [Google 趋势对比](https://feedmcp.com/zh/apis/google_trends/keywords/compare/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 2 到 5 个词放在同一把尺子上比搜索热度：每个词一条走势，最高的那一刻是 100，最近一小时到 2004 年至今都能看，可选国家 | $0.0062 |
| [Google 搜索联想词](https://feedmcp.com/zh/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 在 Google 搜索框里输入一个词时，下拉框里联想出来的词，最多 10 个，可选网页、图片、新闻、YouTube 和购物，以及国家和语言，用来找长尾关键词 | $0.003 |
| [Google 热搜榜](https://feedmcp.com/zh/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个国家或地区现在在 Google 上突然热起来的 10 个搜索词：大概搜索量、什么时候开始热、相关新闻的标题和链接，支持 52 个国家和地区 | $0.003 |
| [Google 趋势分地区热度](https://feedmcp.com/zh/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个词在哪些国家搜得最多，选了国家就看各个州或省；一次最多 5 个词，可以比较每个地方更常搜哪一个。时间从最近一天到五年 | $0.003 |
| [Google 趋势相关词](https://feedmcp.com/zh/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 搜一个词的人还搜什么：最常搜的最多 25 个，带相对热度；涨得最快的最多 25 个，带涨幅。可选国家、时间和搜索类型，用来找新词和选题 | $0.003 |

## 怎么调用

```bash
curl -G "https://api.feedmcp.com/v1/google_trends/keywords/history/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "keyword=running shoes"
```

返回哪些字段见[接口页](https://feedmcp.com/zh/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Google 趋势 MCP 专属接入页](https://feedmcp.com/zh/mcp/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「「air fryer」最近五年的热度怎么变，每年哪几个月最高？」
- 「美国、日本和德国现在的 Google 热搜各是什么，和什么新闻有关？」
- 「「labubu」在哪些国家搜得最多？最近一年涨得最快的相关词是什么？」
- 「从「wireless earbuds」出发，挖 50 个英文长尾词，按购买意图分组」
- 「在美国各州，chatgpt 和 gemini 哪个搜得更多？」

## 常见问题

### 多少钱一次？

每次 $0.003 起，每个接口的价格见上表。参数错误、平台出错、超时都不收费。「Google 趋势走势」「Google 趋势对比」查了没有数据也算一次，照常收费。新用户注册送试用额度，不用绑卡。

### 需要 Google 账号或 API Key 吗？

不需要。有 FeedMCP 的 API Key 就能查。

### 热度是搜索次数吗？

不是。走势、分地区热度和相关词都是 0–100 的相对热度，最高的是 100。热搜榜给的是大概搜索量，例如 2000+。要搜索次数，用[关键词搜索量和难度](https://feedmcp.com/zh/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

### 能查哪些国家？

热搜榜有 52 个国家和地区，分地区热度和相关词有 61 个，也可以看全球。具体名单在每个接口的 `country` 参数里。

### 超时时间设多久？

60 秒。多数几秒到二十秒返回，少数要更久。

---

网页版: https://feedmcp.com/zh/apis/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/google_trends/](https://feedmcp.com/zh/apis/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
