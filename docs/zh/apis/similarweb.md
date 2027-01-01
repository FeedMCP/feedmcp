---
title: "Similarweb 网站流量 API（2026 第三方）：月访问量、流量来源、同类网站和受众 | FeedMCP"
description: "第三方 Similarweb 数据 API：传域名查月访问量、跳出率、全球和国家排名、国家占比、流量来源和搜索词，还能列出最多 20 个同类网站、查访问者的性别年龄。不需要 Similarweb 账号，没有数据不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/similarweb/"
---
[数据接口](../apis.md) / Similarweb


# Similarweb 网站流量 API

传一个域名，拿到这个网站的月访问量、跳出率、排名、访问最多的国家、流量来源和带来流量的搜索词，也能查它的同类网站和访问者的性别、年龄、兴趣。用来看竞品、找新竞品、筛合作网站。数字是 Similarweb 的估算。每次 **$0.003 起**，按次付费，**没有数据不收费**。

## 3 个接口

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Similarweb 网站流量](https://feedmcp.com/zh/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个网站的流量估算：月访问量、跳出率、每次看几页、平均停留多久、全球和国家排名、前 5 个国家占比、前三大流量来源、社交来源、带来流量的搜索词、同类网站和公司信息 | $0.006 |
| [Similarweb 同类网站](https://feedmcp.com/zh/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 和一个网站最像的网站，最多 20 个：域名、相似度、月访问量、类目、在主要国家的排名和网站介绍，用来找竞品 | $0.003 |
| [Similarweb 网站受众](https://feedmcp.com/zh/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个网站的访问者是谁：男女比例、年龄分布、还常看哪些类目、话题和网站，以及自然搜索和付费搜索各占多少 | $0.006 |

## 怎么调用

```bash
curl -G "https://api.feedmcp.com/v1/similarweb/sites/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "domain=nike.com"
```

返回哪些字段见[接口页](https://feedmcp.com/zh/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Similarweb MCP 专属接入页](https://feedmcp.com/zh/mcp/similarweb/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「查一下 nike.com、adidas.com 和 puma.com 的月访问量、跳出率和前 5 个国家，列成表」
- 「找出和这个网站最像的 20 个网站，按月访问量排序（给域名）」
- 「这个网站的访问者多大年纪、男女比例如何，还常看哪些网站？」
- 「这 10 个独立站里，哪些每月访问超过 10 万次？」

## 常见问题

### 多少钱一次？

每次 $0.003 起，每个接口的价格见上表。没有数据、参数错误、平台出错、超时都不收费。新用户注册送试用额度，不用绑卡。

### 需要 Similarweb 账号吗？

不需要。有 FeedMCP 的 API Key 就能查。

### 数据多久更新一次？

按月更新，返回里的 `month` 是哪个月的数据。

### 小网站也能查吗？

多数能查到访问量。访问量太小的网站可能没有同类网站、年龄这些数据，这时返回 404，不收费。

### 超时时间设多久？

60 秒。多数几秒到二十秒返回，少数要更久。

---

网页版: https://feedmcp.com/zh/apis/similarweb/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/similarweb/](https://feedmcp.com/zh/apis/similarweb/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
