---
title: "沃尔玛数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「沃尔玛数据」Agent Skill：用户需要沃尔玛的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 4 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-walmart/"
---
# 沃尔玛数据（Agent Skill）

FeedMCP 的「沃尔玛数据」Agent Skill：用户需要沃尔玛的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 4 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在沃尔玛搜空气炸锅，列出价格和评分
- 这个沃尔玛商品的评价在抱怨什么？
- 比一比沃尔玛和亚马逊的价格
- 沃尔玛这个类目里什么卖得最好？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`walmart.products.search`](https://feedmcp.com/zh/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 沃尔玛商品搜索 | $0.006 |
| [`walmart.products.get`](https://feedmcp.com/zh/apis/walmart/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 沃尔玛商品详情 | $0.003 |
| [`walmart.categories.products.list`](https://feedmcp.com/zh/apis/walmart/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 沃尔玛类目商品 | $0.003 |
| [`walmart.products.reviews.list`](https://feedmcp.com/zh/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 沃尔玛商品评价 | $0.006 |

## 做法

1. 先看用户给的是什么。商品 ID 是商品链接 /ip/ 后面的数字；类目是类目链接末尾的数字，例如 3944_1089430_37807；也可以直接传链接
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-walmart/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-walmart/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「沃尔玛数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-walmart/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-walmart/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-walmart/](https://feedmcp.com/zh/skills/feedmcp-walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
