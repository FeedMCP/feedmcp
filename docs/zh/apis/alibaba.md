---
title: "阿里国际站数据 API（2026 第三方）：找供应商、阶梯价、起订量和认证 | FeedMCP"
description: "不需要阿里国际站账号的第三方 API：按英文关键词搜批发商品，带阶梯价、起订量、销量和供应商的国家、年限、评分，每页 48 个（$0.006）；商品详情带规格、参数、认证和准时交货率（$0.003）。失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/alibaba/"
---
[数据接口](../apis.md) / 阿里国际站


# 阿里国际站数据 API

通过统一第三方 REST API 和远程 MCP 调用 2 个阿里国际站公开数据接口，覆盖商品和搜索，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要阿里国际站账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 2 个接口

### 商品（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [阿里国际站商品搜索](https://feedmcp.com/zh/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按英文关键词搜阿里国际站的批发商品：标题、价格区间、阶梯价、起订量、销量、认证，以及供应商的国家、年限和评分，可按销量排序、按价格和供应商国家筛选，每页 48 个，最多 10 页 | $0.006 |
| [阿里国际站商品详情](https://feedmcp.com/zh/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个阿里国际站商品的标题、描述、价格区间、阶梯价、起订量、销量、规格、参数、认证、图片、视频和发货国家，以及供应商的年限、评分、评价数和准时交货率 | $0.003 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [阿里国际站 MCP 专属接入页](https://feedmcp.com/zh/mcp/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「在阿里国际站搜 yoga mat，列出阶梯价、起订量和供应商评分」
- 「找越南的 LED 灯带供应商，按销量排」
- 「看看这个阿里国际站商品的认证和准时交货率（贴上商品链接）」

## 常见问题

### 阿里国际站接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要阿里国际站账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

商品 ID 是商品链接末尾 .html 前面的数字；也可以直接传商品链接。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读阿里国际站？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个阿里国际站商品的价格和规格」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/alibaba/](https://feedmcp.com/zh/apis/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
