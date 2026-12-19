---
title: "Google 广告透明中心数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「Google 广告透明中心数据」Agent Skill：用户需要Google 广告透明中心的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-google/"
---
# Google 广告透明中心数据（Agent Skill）

FeedMCP 的「Google 广告透明中心数据」Agent Skill：用户需要Google 广告透明中心的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 这个公司在 Google 上投了哪些广告？
- 在 Google 广告透明中心搜这个广告主
- 这条 Google 广告的素材和投放地区

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`google.advertisers.ads.list`](https://feedmcp.com/zh/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google 广告主的广告 | $0.006 |
| [`google.ads.get`](https://feedmcp.com/zh/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google 广告详情 | $0.006 |
| [`google.advertisers.search`](https://feedmcp.com/zh/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google 广告主搜索 | $0.006 |

## 做法

1. 先看用户给的是什么。广告主用 AR 开头的 ID（用广告主搜索找），也可以直接用网站域名；广告用广告链接，或者「AR…/CR…」
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-google/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-google/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「Google 广告透明中心数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-google/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-google/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-google/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-google/](https://feedmcp.com/zh/skills/feedmcp-google/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
