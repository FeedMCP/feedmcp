---
title: "Semrush 数据 API（第三方）：权威分、自然流量、关键词难度和搜索量 | FeedMCP"
description: "第三方 Semrush 数据 API：传域名查权威分、自然和付费流量、排名词、外链和流量最大的 10 个词，传关键词查搜索量、难度、每次点击的广告价、搜索意图和相关词，可选 100 个国家。不需要 Semrush 账号，按次付费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/semrush/"
---
[数据接口](../apis.md) / Semrush


# Semrush 数据 API：网站概况和关键词

传一个域名，拿到 Semrush 的权威分、每月自然流量和付费流量、排名词数、外链，以及带来最多流量的 10 个词；传一个关键词，拿到搜索量、难度、每次点击的广告价、搜索意图和最多 60 个相关词、问句。可选 100 个国家。每次 **$0.0124 起**，按次付费，**失败不收费**。

## 2 个接口

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Semrush 网站概况](https://feedmcp.com/zh/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个网站的 Semrush 数据：权威分、每月自然流量和排名词数、流量值多少广告费、付费流量、外链、有多少个网站链接过来、在 AI 回答里的可见度，以及带来最多流量的 10 个词，可选国家 | $0.0124 |
| [Semrush 关键词数据](https://feedmcp.com/zh/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个关键词在 Semrush 上的月搜索量、难度、每次点击的广告价、广告竞争度和搜索意图，再给最多 30 个相关词和 30 个问句，每个都带搜索量和难度，可选国家 | $0.0124 |

## 怎么调用

```bash
curl -G "https://api.feedmcp.com/v1/semrush/domains/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "domain=nike.com"
```

返回哪些字段见[接口页](https://feedmcp.com/zh/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Semrush MCP 专属接入页](https://feedmcp.com/zh/mcp/semrush/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「对比 nike.com、adidas.com 和 puma.com 在美国的自然流量、排名词数和权威分」
- 「这个网站靠哪些词带来流量，各排第几？（给域名）」
- 「「air fryer」在英国每月搜多少次，难度多少，大家还会问什么？」
- 「这 5 个竞品里，谁在投搜索广告，每月大约花多少？」

## 常见问题

### 多少钱一次？

每次 $0.0124 起，每个接口的价格见上表。参数错误、平台出错、超时都不收费。「Semrush 网站概况」查了没有数据也算一次，照常收费。新用户注册送试用额度，不用绑卡。

### 需要 Semrush 账号吗？

不需要。有 FeedMCP 的 API Key 就能查。

### 流量是全球的吗？

不是，是 `country` 这一个国家的，默认美国。要看几个国家就分别查。权威分和外链是全球的。

### 和 Ahrefs 的数字为什么不一样？

两家各自估算，方法不同。对比几个网站时用同一家的数字。

### 超时时间设多久？

60 秒。多数几秒到二十秒返回，少数要更久。

---

网页版: https://feedmcp.com/zh/apis/semrush/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/semrush/](https://feedmcp.com/zh/apis/semrush/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
