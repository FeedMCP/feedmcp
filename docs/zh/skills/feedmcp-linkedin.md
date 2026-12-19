---
title: "LinkedIn数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「LinkedIn数据」Agent Skill：用户需要LinkedIn的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-linkedin/"
---
# LinkedIn数据（Agent Skill）

FeedMCP 的「LinkedIn数据」Agent Skill：用户需要LinkedIn的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 看一下这家公司的 LinkedIn 主页和最近动态
- 搜一下 LinkedIn 上关于这个话题的帖子
- 这家公司在 LinkedIn 上投了什么广告？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`linkedin.posts.search`](https://feedmcp.com/zh/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | LinkedIn 帖子搜索 | $0.006 |
| [`linkedin.posts.get`](https://feedmcp.com/zh/apis/linkedin/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | LinkedIn 帖子详情 | $0.006 |
| [`linkedin.users.get`](https://feedmcp.com/zh/apis/linkedin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | LinkedIn 个人资料 | $0.006 |
| [`linkedin.companies.get`](https://feedmcp.com/zh/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | LinkedIn 公司主页 | $0.006 |
| [`linkedin.companies.posts.list`](https://feedmcp.com/zh/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | LinkedIn 公司发的帖子 | $0.006 |
| [`linkedin.ads.search`](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | LinkedIn 广告搜索 | $0.006 |
| [`linkedin.ads.get`](https://feedmcp.com/zh/apis/linkedin/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | LinkedIn 广告详情 | $0.006 |
| [`linkedin.posts.transcript.get`](https://feedmcp.com/zh/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | LinkedIn 视频字幕 | $0.006 |

## 做法

1. 先看用户给的是什么。个人用主页链接 /in/ 后面那一串，公司用 /company/ 后面那一串；帖子用帖子链接，或者帖子 ID（activity 后面的数字）
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-linkedin/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-linkedin/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「LinkedIn数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-linkedin/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-linkedin/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-linkedin/](https://feedmcp.com/zh/skills/feedmcp-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
