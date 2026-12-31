---
title: "速卖通数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「速卖通数据」Agent Skill：用户需要速卖通的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-aliexpress/"
---
# 速卖通数据（Agent Skill）

FeedMCP 的「速卖通数据」Agent Skill：用户需要速卖通的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在速卖通搜手机壳，按销量排
- 这个速卖通商品各规格的价格、库存和运费
- 这个速卖通商品的评价都在说什么？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`aliexpress.products.search`](https://feedmcp.com/zh/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 速卖通商品搜索 | $0.006 |
| [`aliexpress.products.get`](https://feedmcp.com/zh/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 速卖通商品详情 | $0.006 |
| [`aliexpress.products.reviews.list`](https://feedmcp.com/zh/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 速卖通商品评价 | $0.006 |

## 做法

1. 先看用户给的是什么。商品 ID 是商品链接 /item/ 后面的数字；也可以直接传商品链接
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-aliexpress/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-aliexpress/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「速卖通数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-aliexpress/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-aliexpress/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-aliexpress/](https://feedmcp.com/zh/skills/feedmcp-aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
