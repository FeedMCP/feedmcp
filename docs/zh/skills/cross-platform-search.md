---
title: "一次搜全网 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「一次搜全网」Agent Skill：用户想一次搜多个平台，而不是一个个搜时，让 Claude、Codex、Cursor 等 AI 按步骤调用 1 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/cross-platform-search/"
---
# 一次搜全网（Agent Skill）

FeedMCP 的「一次搜全网」Agent Skill：用户想一次搜多个平台，而不是一个个搜时，让 Claude、Codex、Cursor 等 AI 按步骤调用 1 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 这个关键词在各个平台一次性搜一下
- 全网有哪些关于这个话题的内容？
- 同时搜小红书、抖音、B站、微博

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`search.posts`](https://feedmcp.com/zh/social-listening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills#cross-platform-search) | 一个关键词同时搜多个平台，合并成一个列表 | 按实际搜到的平台合计（最多 16 个平台），只收成功的平台 |

## 做法

1. 用关键词调用 `search.posts`；用户指定了平台就只搜这些。
2. 看各平台的结果，记下哪些平台相关内容最多。
3. 需要的话，再用该平台自己的搜索或评论接口深挖。

## 安装

- SKILL.md：[/.well-known/agent-skills/cross-platform-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/cross-platform-search/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「一次搜全网」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/cross-platform-search/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/cross-platform-search/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/cross-platform-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/cross-platform-search/](https://feedmcp.com/zh/skills/cross-platform-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
