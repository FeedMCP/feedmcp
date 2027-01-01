---
title: "网页 SEO 体检和测速 API：收录、标签、AI 爬虫和打开速度 | FeedMCP"
description: "一个接口查网页能不能被收录、标题、描述、标准网址、结构化数据，以及 robots.txt 有没有拦住 GPTBot、ClaudeBot、PerplexityBot，直接给出问题清单；另一个接口用 Google Lighthouse 测打开速度。打不开的网页不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/web/"
---
[数据接口](../apis.md) / 网页检测


# 网页 SEO 体检和测速 API

传一个网址，检查这个网页能不能被搜索引擎收录、标题和标签有没有问题、有没有拦住 ChatGPT、Claude、Perplexity 的爬虫，再用 Google Lighthouse 测它打开有多快。自己的网站、客户的网站和竞品的网页都能查。每次 **$0.003 起**，按次付费，**没有数据不收费**。

## 2 个接口

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [网页 SEO 体检](https://feedmcp.com/zh/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 检查一个网页的 SEO：能不能被收录、标题和描述、标准网址、h1、图片替代文字、内外链数量、结构化数据、分享卡片、多语言标记，以及 robots.txt 有没有拦住 Google 和 ChatGPT、Claude、Perplexity 的爬虫，并按轻重列出问题 | $0.003 |
| [网页测速](https://feedmcp.com/zh/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 用 Google Lighthouse 现场测一个网页：性能、无障碍、最佳做法和 SEO 四项得分，LCP、CLS、TBT 等加载用时，网页多大，以及没通过的检查项。可选手机或电脑，一般一分钟多 | $0.0155 |

## 怎么调用

```bash
curl -G "https://api.feedmcp.com/v1/web/pages/audit/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "url=https://www.example.com/"
```

返回哪些字段见[接口页](https://feedmcp.com/zh/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [网页检测 MCP 专属接入页](https://feedmcp.com/zh/mcp/web/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「检查一下这个网页的 SEO，把要改的按轻重列出来（贴上网址）」
- 「这 10 个网页有哪些拦住了 ChatGPT 或 Claude 的爬虫？」
- 「测一下这个网页在手机上打开有多快，最该先改哪 3 处？」
- 「对比我的产品页和竞品的产品页，标题、描述和结构化数据差在哪里」

## 常见问题

### 多少钱一次？

每次 $0.003 起，每个接口的价格见上表。没有数据、参数错误、平台出错、超时都不收费。新用户注册送试用额度，不用绑卡。

### 需要证明网站是我的吗？

不需要。只读公开网页，竞品的网页也能查。

### 能检查整个网站吗？

一次查一个网页。想查整站，先从站点地图拿到网址，再逐个查；体检结果里的 `robots_txt.sitemaps` 就是站点地图的地址。

### 会执行网页里的 JavaScript 吗？

SEO 体检不执行，看到的和多数 AI 爬虫一样；测速会用真实的 Chrome 打开网页。

### 超时时间设多久？

60 秒。多数几秒到二十秒返回，少数要更久。

---

网页版: https://feedmcp.com/zh/apis/web/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/web/](https://feedmcp.com/zh/apis/web/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
