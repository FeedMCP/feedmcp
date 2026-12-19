---
title: "微信公众号数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「微信公众号数据」Agent Skill：用户需要微信公众号的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-wechat-mp/"
---
# 微信公众号数据（Agent Skill）

FeedMCP 的「微信公众号数据」Agent Skill：用户需要微信公众号的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 把这篇公众号文章转成 Markdown
- 这个公众号的历史文章
- 在微信里搜这个话题的文章

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`wechat_mp.articles.get`](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号文章全文 | $0.03 |
| [`wechat_mp.articles.stats`](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号文章阅读数和互动 | $0.03 |
| [`wechat_mp.articles.comments.list`](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号文章留言 | $0.03 |
| [`wechat_mp.accounts.get`](https://feedmcp.com/zh/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号资料 | $0.03 |
| [`wechat_mp.accounts.articles.list`](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号历史文章 | $0.03 |
| [`wechat_mp.articles.comments.replies.list`](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号留言的回复 | $0.03 |
| [`wechat_mp.articles.search`](https://feedmcp.com/zh/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号文章搜索 | $0.03 |
| [`wechat_mp.accounts.owner.get`](https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号主体信息 | $0.22 |

## 做法

1. 先看用户给的是什么。文章用 mp.weixin.qq.com 的文章链接；公众号用 gh_ 开头的原始 ID 或微信号
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-wechat-mp/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-wechat-mp/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「微信公众号数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-wechat-mp/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-wechat-mp/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-wechat-mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-wechat-mp/](https://feedmcp.com/zh/skills/feedmcp-wechat-mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
