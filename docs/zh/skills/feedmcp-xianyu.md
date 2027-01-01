---
title: "闲鱼数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「闲鱼数据」Agent Skill：用户需要闲鱼的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 4 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-xianyu/"
---
# 闲鱼数据（Agent Skill）

FeedMCP 的「闲鱼数据」Agent Skill：用户需要闲鱼的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 4 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 闲鱼上二手 iPhone 15 Pro 现在什么价？
- 找 500 到 3000 元的二手相机，按最新发布排
- 看看这个闲鱼商品的成色和想要人数
- 这个闲鱼卖家还在卖什么？
- 闲鱼现在的热搜词是什么？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`xianyu.products.search`](https://feedmcp.com/zh/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 闲鱼商品搜索 | $0.025 |
| [`xianyu.products.get`](https://feedmcp.com/zh/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 闲鱼商品详情 | $0.025 |
| [`xianyu.sellers.products.list`](https://feedmcp.com/zh/apis/xianyu/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 闲鱼卖家在售商品 | $0.003 |
| [`xianyu.trends.list`](https://feedmcp.com/zh/apis/xianyu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 闲鱼热搜词 | $0.003 |

## 做法

1. 先看用户给的是什么。商品 ID 是商品链接 goofish.com/item?id= 后面的数字；也可以直接传商品链接。卖家 ID 是商品结果里的 shop.id
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-xianyu/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-xianyu/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「闲鱼数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-xianyu/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-xianyu/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-xianyu/](https://feedmcp.com/zh/skills/feedmcp-xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
