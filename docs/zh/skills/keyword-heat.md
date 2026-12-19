---
title: "关键词热度 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「关键词热度」Agent Skill：用户想看某个词在抖音、微信、小红书上的热度走势时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/keyword-heat/"
---
# 关键词热度（Agent Skill）

FeedMCP 的「关键词热度」Agent Skill：用户想看某个词在抖音、微信、小红书上的热度走势时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 这个词在抖音和微信的热度走势怎么样？
- 这两个品牌词哪个更火？
- 和这个关键词相关的搜索词有哪些？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`douyin.index.keywords.history`](https://feedmcp.com/zh/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数关键词指数 | $0.01 |
| [`douyin.index.keywords.related`](https://feedmcp.com/zh/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数关联词 | $0.003 |
| [`douyin.index.keywords.audience.get`](https://feedmcp.com/zh/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数关键词人群画像 | $0.003 |
| [`wechat.index.history`](https://feedmcp.com/zh/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微信指数 | $0.22 |
| [`wechat.keywords.related`](https://feedmcp.com/zh/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微信搜一搜联想词 | $0.22 |
| [`xiaohongshu.pgy.keywords.metrics`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英关键词概览 | $0.06 |
| [`xiaohongshu.pgy.keywords.history`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英关键词每日指数 | $0.06 |
| [`xiaohongshu.pgy.keywords.related`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英关键词关联词 | $0.06 |

## 做法

1. 拉关键词在用户关心的各平台的历史热度。
2. 对比峰值和走势；两个词就放在同一条时间线上比。
3. 补上相关词，给出可以做的选题或投放词。

## 不写代码先试试

[免费在线工具 →](https://feedmcp.com/zh/tools/wechat-index/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 安装

- SKILL.md：[/.well-known/agent-skills/keyword-heat/SKILL.md](https://feedmcp.com/.well-known/agent-skills/keyword-heat/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「关键词热度」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/keyword-heat/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/keyword-heat/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/keyword-heat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/keyword-heat/](https://feedmcp.com/zh/skills/keyword-heat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
