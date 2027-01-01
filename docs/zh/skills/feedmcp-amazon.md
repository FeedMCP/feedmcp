---
title: "亚马逊数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「亚马逊数据」Agent Skill：用户需要亚马逊的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 9 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-amazon/"
---
# 亚马逊数据（Agent Skill）

FeedMCP 的「亚马逊数据」Agent Skill：用户需要亚马逊的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 9 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在亚马逊搜水杯，列出价格和评分
- 看看这个亚马逊商品的价格和排名
- 这个亚马逊商品现在是历史低价吗？
- 这个亚马逊商品有哪些卖家在卖？
- 亚马逊厨房类目的畅销榜
- 这个 ASIN 的评价在抱怨什么？
- 这个亚马逊商品还剩多少库存？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`amazon.products.search`](https://feedmcp.com/zh/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 亚马逊商品搜索 | $0.01 |
| [`amazon.products.get`](https://feedmcp.com/zh/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 亚马逊商品详情 | $0.006 |
| [`amazon.products.price_history.get`](https://feedmcp.com/zh/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 亚马逊商品历史价格 | $0.025 |
| [`amazon.products.offers.list`](https://feedmcp.com/zh/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 亚马逊各卖家报价 | $0.025 |
| [`amazon.products.stock.get`](https://feedmcp.com/zh/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 亚马逊商品库存 | $0.0087 |
| [`amazon.sellers.products.list`](https://feedmcp.com/zh/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 亚马逊卖家的商品 | $0.003 |
| [`amazon.products.reviews.list`](https://feedmcp.com/zh/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 亚马逊商品评价 | $0.006 |
| [`amazon.bestsellers.list`](https://feedmcp.com/zh/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 亚马逊畅销榜 | $0.006 |
| [`amazon.categories.products.list`](https://feedmcp.com/zh/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 亚马逊类目商品 | $0.03 |

## 做法

1. 先看用户给的是什么。商品 ID 是 ASIN：商品链接 /dp/ 后面的 10 位字母数字；也可以直接传商品链接，国家站以链接为准。卖家 ID 以 A 开头，在链接的 seller= 或 me= 后面
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-amazon/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-amazon/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「亚马逊数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-amazon/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-amazon/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-amazon/](https://feedmcp.com/zh/skills/feedmcp-amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
