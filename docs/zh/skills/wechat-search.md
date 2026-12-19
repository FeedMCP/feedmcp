---
title: "微信搜一搜 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「微信搜一搜」Agent Skill：用户想按关键词搜公众号文章或公众号时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/wechat-search/"
---
# 微信搜一搜（Agent Skill）

FeedMCP 的「微信搜一搜」Agent Skill：用户想按关键词搜公众号文章或公众号时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在微信里搜一下关于这个话题的公众号文章
- 搜几个做母婴的公众号
- 微信上有哪些文章提到了我们品牌？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`wechat_mp.articles.search`](https://feedmcp.com/zh/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号文章搜索 | $0.03 |
| [`wechat.accounts.search`](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微信账号搜索 | $0.03 |
| [`wechat_mp.accounts.owner.get`](https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号主体信息 | $0.22 |

## 做法

1. 用关键词搜文章或公众号。
2. 打开前几条看正文或账号资料。
3. 用户需要时查询公众号的主体信息。

## 安装

- SKILL.md：[/.well-known/agent-skills/wechat-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/wechat-search/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「微信搜一搜」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/wechat-search/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/wechat-search/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/wechat-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/wechat-search/](https://feedmcp.com/zh/skills/wechat-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
