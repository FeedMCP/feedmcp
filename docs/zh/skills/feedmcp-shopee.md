---
title: "Shopee数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「Shopee数据」Agent Skill：用户需要Shopee的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-shopee/"
---
# Shopee数据（Agent Skill）

FeedMCP 的「Shopee数据」Agent Skill：用户需要Shopee的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在 Shopee 新加坡站搜水杯，按价格排
- 这个 Shopee 商品有哪些规格、哪些有货？
- 这个 Shopee 商品的差评都在说什么？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`shopee.products.search`](https://feedmcp.com/zh/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Shopee 商品搜索 | $0.0099 |
| [`shopee.products.get`](https://feedmcp.com/zh/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Shopee 商品资料和规格 | $0.003 |
| [`shopee.products.reviews.list`](https://feedmcp.com/zh/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Shopee 商品评价 | $0.0203 |

## 做法

1. 先看用户给的是什么。商品 ID 写成「店铺 ID.商品 ID」，例如 365724912.9329460325，就是搜索结果里的 id，要和 country 一起传；直接传商品链接更省事，国家站以链接为准
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-shopee/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-shopee/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「Shopee数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-shopee/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-shopee/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-shopee/](https://feedmcp.com/zh/skills/feedmcp-shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
