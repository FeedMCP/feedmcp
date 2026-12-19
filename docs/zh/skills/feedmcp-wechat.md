---
title: "微信搜一搜数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「微信搜一搜数据」Agent Skill：用户需要微信搜一搜的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-wechat/"
---
# 微信搜一搜数据（Agent Skill）

FeedMCP 的「微信搜一搜数据」Agent Skill：用户需要微信搜一搜的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在微信搜一搜里找这个品牌的公众号
- 查一下这个词的微信指数
- 和这个词相关的微信热词

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`wechat.accounts.search`](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微信账号搜索 | $0.03 |
| [`wechat.index.history`](https://feedmcp.com/zh/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微信指数 | $0.22 |
| [`wechat.keywords.related`](https://feedmcp.com/zh/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微信搜一搜联想词 | $0.22 |

## 做法

1. 先看用户给的是什么。传关键词即可。搜到的公众号用 gh_ 开头的原始 ID，视频号用 v2_…@finder，小程序用 gh_ 开头的原始 ID
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-wechat/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-wechat/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「微信搜一搜数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-wechat/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-wechat/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-wechat/](https://feedmcp.com/zh/skills/feedmcp-wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
