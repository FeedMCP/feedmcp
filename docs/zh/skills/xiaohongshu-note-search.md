---
title: "小红书笔记搜索 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「小红书笔记搜索」Agent Skill：用户想按关键词搜小红书笔记时，让 Claude、Codex、Cursor 等 AI 按步骤调用 2 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/xiaohongshu-note-search/"
---
# 小红书笔记搜索（Agent Skill）

FeedMCP 的「小红书笔记搜索」Agent Skill：用户想按关键词搜小红书笔记时，让 Claude、Codex、Cursor 等 AI 按步骤调用 2 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在小红书搜一下「露营装备」的热门笔记
- 小红书上关于这个产品的笔记有哪些？
- 找一些这个话题的爆款笔记

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`xiaohongshu.notes.search`](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书笔记搜索 | $0.04 |
| [`xiaohongshu.notes.get`](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书笔记详情 | $0.03 |

## 做法

1. 用关键词搜索，按需选择排序（综合、最新、最多点赞）。
2. 需要的话打开前几条拿全文和图片。
3. 总结表现好的切入角度、标题和封面。

## 安装

- SKILL.md：[/.well-known/agent-skills/xiaohongshu-note-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/xiaohongshu-note-search/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「小红书笔记搜索」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/xiaohongshu-note-search/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/xiaohongshu-note-search/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/xiaohongshu-note-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/xiaohongshu-note-search/](https://feedmcp.com/zh/skills/xiaohongshu-note-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
