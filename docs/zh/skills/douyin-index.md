---
title: "抖音指数（巨量算数） Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「抖音指数（巨量算数）」Agent Skill：用户想看抖音的关键词指数、相关词或人群画像时，让 Claude、Codex、Cursor 等 AI 按步骤调用 6 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/douyin-index/"
---
# 抖音指数（巨量算数）（Agent Skill）

FeedMCP 的「抖音指数（巨量算数）」Agent Skill：用户想看抖音的关键词指数、相关词或人群画像时，让 Claude、Codex、Cursor 等 AI 按步骤调用 6 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 「露营」在抖音的指数走势
- 搜这个词的人主要是什么年龄和地区？
- 这个达人在巨量算数上的数据

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`douyin.index.keywords.history`](https://feedmcp.com/zh/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数关键词指数 | $0.01 |
| [`douyin.index.keywords.related`](https://feedmcp.com/zh/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数关联词 | $0.003 |
| [`douyin.index.keywords.audience.get`](https://feedmcp.com/zh/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数关键词人群画像 | $0.003 |
| [`douyin.index.trends.list`](https://feedmcp.com/zh/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数实时热点 | $0.003 |
| [`douyin.index.creators.metrics`](https://feedmcp.com/zh/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数达人核心指标 | $0.003 |
| [`douyin.index.creators.audience.get`](https://feedmcp.com/zh/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数达人粉丝画像 | $0.003 |

## 做法

1. 拉关键词历史看走势。
2. 补上相关词和人群画像。
3. 解释峰值原因和搜索人群。

## 安装

- SKILL.md：[/.well-known/agent-skills/douyin-index/SKILL.md](https://feedmcp.com/.well-known/agent-skills/douyin-index/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「抖音指数（巨量算数）」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/douyin-index/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/douyin-index/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/douyin-index/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/douyin-index/](https://feedmcp.com/zh/skills/douyin-index/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
