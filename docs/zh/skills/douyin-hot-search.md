---
title: "抖音热榜 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「抖音热榜」Agent Skill：用户问抖音现在在热什么时，让 Claude、Codex、Cursor 等 AI 按步骤调用 2 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/douyin-hot-search/"
---
# 抖音热榜（Agent Skill）

FeedMCP 的「抖音热榜」Agent Skill：用户问抖音现在在热什么时，让 Claude、Codex、Cursor 等 AI 按步骤调用 2 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 抖音现在热榜前十是什么？
- 今天抖音有什么热点？
- 这个话题在抖音热榜上排第几？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`douyin.trends.list`](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音热榜 | $0.003 |
| [`douyin.index.trends.list`](https://feedmcp.com/zh/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数实时热点 | $0.003 |

## 做法

1. 拉实时热榜。
2. 返回排好序的话题和热度，并标出用户问到的话题。

## 不写代码先试试

[免费在线工具 →](https://feedmcp.com/zh/tools/hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 安装

- SKILL.md：[/.well-known/agent-skills/douyin-hot-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/douyin-hot-search/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「抖音热榜」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/douyin-hot-search/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/douyin-hot-search/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/douyin-hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/douyin-hot-search/](https://feedmcp.com/zh/skills/douyin-hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
