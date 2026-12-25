---
title: "小红书博主 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「小红书博主」Agent Skill：用户想看小红书博主资料、笔记，或按关键词找博主时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/xiaohongshu-creator/"
---
# 小红书博主（Agent Skill）

FeedMCP 的「小红书博主」Agent Skill：用户想看小红书博主资料、笔记，或按关键词找博主时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 看一下这个小红书博主的资料和最近笔记
- 搜几个小红书上做健身的博主
- 这个博主哪条笔记数据最好？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`xiaohongshu.users.search`](https://feedmcp.com/zh/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书账号搜索 | $0.03 |
| [`xiaohongshu.users.get`](https://feedmcp.com/zh/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书博主资料 | $0.03 |
| [`xiaohongshu.users.notes.list`](https://feedmcp.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书博主的笔记 | $0.03 |

## 做法

1. 没有主页链接就先按关键词搜。
2. 拉资料，再拉笔记列表。
3. 按点赞和收藏排序找出最好的几条。

## 不写代码先试试

[免费在线工具 →](https://feedmcp.com/zh/tools/xiaohongshu-creator-notes-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 安装

- SKILL.md：[/.well-known/agent-skills/xiaohongshu-creator/SKILL.md](https://feedmcp.com/.well-known/agent-skills/xiaohongshu-creator/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「小红书博主」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/xiaohongshu-creator/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/xiaohongshu-creator/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/xiaohongshu-creator/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/xiaohongshu-creator/](https://feedmcp.com/zh/skills/xiaohongshu-creator/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
