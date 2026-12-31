---
title: "Facebook数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「Facebook数据」Agent Skill：用户需要Facebook的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-facebook/"
---
# Facebook数据（Agent Skill）

FeedMCP 的「Facebook数据」Agent Skill：用户需要Facebook的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 这个 Facebook 主页最近发了什么？
- 这条 Facebook 帖子的评论
- 把这个 Facebook 视频转成文字

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`facebook.pages.get`](https://feedmcp.com/zh/apis/facebook/pages/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Facebook 公开主页 | $0.006 |
| [`facebook.pages.posts.list`](https://feedmcp.com/zh/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Facebook 主页的帖子 | $0.006 |
| [`facebook.posts.get`](https://feedmcp.com/zh/apis/facebook/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Facebook 帖子详情 | $0.006 |
| [`facebook.posts.comments.list`](https://feedmcp.com/zh/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Facebook 帖子的评论 | $0.006 |
| [`facebook.posts.transcript.get`](https://feedmcp.com/zh/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Facebook 视频字幕 | $0.006 |
| [`facebook.marketplace.products.search`](https://feedmcp.com/zh/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Facebook Marketplace 搜索 | $0.006 |
| [`facebook.marketplace.products.get`](https://feedmcp.com/zh/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Facebook Marketplace 商品详情 | $0.003 |

## 做法

1. 先看用户给的是什么。公开主页用 facebook.com/ 后面的名字或数字 ID，也可以直接传主页链接；帖子用帖子链接
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-facebook/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-facebook/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「Facebook数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-facebook/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-facebook/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-facebook/](https://feedmcp.com/zh/skills/feedmcp-facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
