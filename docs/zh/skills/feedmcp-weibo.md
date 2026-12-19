---
title: "微博数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「微博数据」Agent Skill：用户需要微博的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-weibo/"
---
# 微博数据（Agent Skill）

FeedMCP 的「微博数据」Agent Skill：用户需要微博的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 微博上关于这件事怎么说？
- 微博热搜现在是什么？
- 这个博主最近的微博

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`weibo.trends.list`](https://feedmcp.com/zh/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博热搜榜 | $0.003 |
| [`weibo.posts.get`](https://feedmcp.com/zh/apis/weibo/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 单条微博 | $0.003 |
| [`weibo.posts.comments.list`](https://feedmcp.com/zh/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博评论 | $0.003 |
| [`weibo.users.get`](https://feedmcp.com/zh/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博用户资料 | $0.003 |
| [`weibo.users.posts.list`](https://feedmcp.com/zh/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博用户发的微博 | $0.003 |
| [`weibo.posts.search`](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博实时搜索 | $0.003 |
| [`weibo.comments.replies.list`](https://feedmcp.com/zh/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博评论的回复 | $0.003 |
| [`weibo.users.search`](https://feedmcp.com/zh/apis/weibo/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博账号搜索 | $0.003 |

## 做法

1. 先看用户给的是什么。微博 ID 是微博链接里的数字或字母串；用户 ID 是主页链接 /u/ 后面的数字
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-weibo/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-weibo/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「微博数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-weibo/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-weibo/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-weibo/](https://feedmcp.com/zh/skills/feedmcp-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
