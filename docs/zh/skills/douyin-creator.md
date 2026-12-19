---
title: "抖音博主与作品 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「抖音博主与作品」Agent Skill：用户想看抖音博主资料、作品列表，或按关键词找博主时，让 Claude、Codex、Cursor 等 AI 按步骤调用 4 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/douyin-creator/"
---
# 抖音博主与作品（Agent Skill）

FeedMCP 的「抖音博主与作品」Agent Skill：用户想看抖音博主资料、作品列表，或按关键词找博主时，让 Claude、Codex、Cursor 等 AI 按步骤调用 4 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 导出这个抖音博主的全部作品
- 这个博主粉丝多少、最近发了什么？
- 搜几个抖音上做家居的博主

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`douyin.users.search`](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号搜索 | $0.003 |
| [`douyin.users.get`](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号资料 | $0.003 |
| [`douyin.users.videos.list`](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号的作品 | $0.003 |
| [`douyin.users.history`](https://feedmcp.com/zh/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号每日数据 | $0.003 |

## 做法

1. 解析博主：主页链接或 sec_uid 可以直接用，否则按名字搜。
2. 拉资料，再翻页拉作品列表。
3. 按点赞或分享排序找爆款；粉丝增长看历史数据。

## 不写代码先试试

[免费在线工具 →](https://feedmcp.com/zh/tools/douyin-creator-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 安装

- SKILL.md：[/.well-known/agent-skills/douyin-creator/SKILL.md](https://feedmcp.com/.well-known/agent-skills/douyin-creator/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「抖音博主与作品」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/douyin-creator/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/douyin-creator/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/douyin-creator/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/douyin-creator/](https://feedmcp.com/zh/skills/douyin-creator/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
