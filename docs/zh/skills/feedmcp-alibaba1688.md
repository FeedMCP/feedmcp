---
title: "1688数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「1688数据」Agent Skill：用户需要1688的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 9 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-alibaba1688/"
---
# 1688数据（Agent Skill）

FeedMCP 的「1688数据」Agent Skill：用户需要1688的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 9 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在 1688 找这个产品的货源
- 用这张图在 1688 找同款
- 这个 1688 商品的批发价和起订量
- 这个 1688 商品的买家评价怎么样？
- 在 1688 找做这个产品的工厂
- 这家 1688 工厂卖什么，阶梯价是多少？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`alibaba1688.products.search`](https://feedmcp.com/zh/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 1688 商品搜索 | $0.01 |
| [`alibaba1688.products.get`](https://feedmcp.com/zh/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 1688 商品详情 | $0.01 |
| [`alibaba1688.products.reviews.list`](https://feedmcp.com/zh/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 1688 商品评价 | $0.025 |
| [`alibaba1688.products.image.search`](https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 1688 以图搜货 | $0.025 |
| [`alibaba1688.shops.get`](https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 1688 店铺资料 | $0.006 |
| [`alibaba1688.shops.products.list`](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 1688 店铺的商品 | $0.025 |
| [`alibaba1688.factories.search`](https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 1688 工厂搜索 | $0.025 |
| [`alibaba1688.factories.products.list`](https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 1688 工厂的商品 | $0.0079 |
| [`alibaba1688.factories.get`](https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 1688 工厂档案 | $0.006 |

## 做法

1. 先看用户给的是什么。商品 ID 是商品链接 /offer/ 后面的数字；也可以直接传商品链接
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-alibaba1688/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-alibaba1688/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「1688数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-alibaba1688/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-alibaba1688/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-alibaba1688/](https://feedmcp.com/zh/skills/feedmcp-alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
