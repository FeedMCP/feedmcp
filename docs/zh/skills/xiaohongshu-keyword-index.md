---
title: "小红书关键词热度（蒲公英） Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「小红书关键词热度（蒲公英）」Agent Skill：用户想看小红书蒲公英的关键词热度数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 4 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/xiaohongshu-keyword-index/"
---
# 小红书关键词热度（蒲公英）（Agent Skill）

FeedMCP 的「小红书关键词热度（蒲公英）」Agent Skill：用户想看小红书蒲公英的关键词热度数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 4 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 「早C晚A」在小红书的热度怎么样？
- 这个词在小红书的搜索趋势
- 小红书上和这个词相关的热词有哪些？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`xiaohongshu.pgy.keywords.metrics`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英关键词概览 | $0.06 |
| [`xiaohongshu.pgy.keywords.history`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英关键词每日指数 | $0.06 |
| [`xiaohongshu.pgy.keywords.related`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英关键词关联词 | $0.06 |
| [`xiaohongshu.pgy.notes.trending`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英内容广场热门笔记 | $0.06 |

## 做法

1. 拉关键词当前热度。
2. 拉历史看走势。
3. 列出相关词和热门笔记作为选题参考。

## 安装

- SKILL.md：[/.well-known/agent-skills/xiaohongshu-keyword-index/SKILL.md](https://feedmcp.com/.well-known/agent-skills/xiaohongshu-keyword-index/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「小红书关键词热度（蒲公英）」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/xiaohongshu-keyword-index/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/xiaohongshu-keyword-index/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/xiaohongshu-keyword-index/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/xiaohongshu-keyword-index/](https://feedmcp.com/zh/skills/xiaohongshu-keyword-index/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
