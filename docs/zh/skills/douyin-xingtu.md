---
title: "抖音星图达人 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「抖音星图达人」Agent Skill：用户想看抖音星图的达人数据：报价、受众、传播时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/douyin-xingtu/"
---
# 抖音星图达人（Agent Skill）

FeedMCP 的「抖音星图达人」Agent Skill：用户想看抖音星图的达人数据：报价、受众、传播时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 这个达人的星图报价和受众画像
- 在星图上搜美食类达人
- 和这个达人相似的星图达人有哪些？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`douyin.xingtu.creators.lookup`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号换星图 ID | $0.003 |
| [`douyin.xingtu.creators.search`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人搜索 | $0.006 |
| [`douyin.xingtu.creators.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人资料 | $0.006 |
| [`douyin.xingtu.creators.rates.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人报价 | $0.06 |
| [`douyin.xingtu.creators.audience.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人观众画像 | $0.006 |
| [`douyin.xingtu.creators.metrics`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人传播数据 | $0.006 |
| [`douyin.xingtu.creators.similar.list`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图相似达人 | $0.003 |
| [`douyin.xingtu.creators.videos.list`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人的作品 | $0.006 |

## 做法

1. 用抖音主页链接 lookup，或按品类搜星图。
2. 拉资料、报价、传播指标和受众。
3. 用相似达人扩展候选名单。

## 安装

- SKILL.md：[/.well-known/agent-skills/douyin-xingtu/SKILL.md](https://feedmcp.com/.well-known/agent-skills/douyin-xingtu/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「抖音星图达人」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/douyin-xingtu/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/douyin-xingtu/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/douyin-xingtu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/douyin-xingtu/](https://feedmcp.com/zh/skills/douyin-xingtu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
