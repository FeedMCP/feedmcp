---
title: "得物数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「得物数据」Agent Skill：用户需要得物的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-dewu/"
---
# 得物数据（Agent Skill）

FeedMCP 的「得物数据」Agent Skill：用户需要得物的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 这双鞋在得物现在卖多少钱？
- 这件得物商品的发售价和货号是什么？
- 比一比这双鞋在得物和闲鱼的价格
- 在得物搜这个货号
- 这双鞋每个尺码多少钱？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`dewu.products.search`](https://feedmcp.com/zh/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 得物商品搜索 | $0.0159 |
| [`dewu.products.sizes.get`](https://feedmcp.com/zh/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 得物各尺码价格 | $0.003 |
| [`dewu.products.get`](https://feedmcp.com/zh/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 得物商品价格 | $0.025 |

## 做法

1. 先看用户给的是什么。国内得物的商品编号（SPU）是商品链接 spuId= 后面的数字；也可以直接传商品链接或分享链接。商品搜索返回的是国际站编号，只能拿去查各尺码价格，那里会给出对应的 SPU
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-dewu/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-dewu/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「得物数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-dewu/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-dewu/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-dewu/](https://feedmcp.com/zh/skills/feedmcp-dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
