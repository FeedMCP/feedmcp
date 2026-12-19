---
title: "广告库调研 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「广告库调研」Agent Skill：用户想看竞品在投的广告、素材和卖点时，让 Claude、Codex、Cursor 等 AI 按步骤调用 12 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/ad-library-research/"
---
# 广告库调研（Agent Skill）

FeedMCP 的「广告库调研」Agent Skill：用户想看竞品在投的广告、素材和卖点时，让 Claude、Codex、Cursor 等 AI 按步骤调用 12 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 竞品最近在 Facebook 和 Google 上投了什么广告？
- 搜一下这个品类在 TikTok 上的广告
- 这个品牌的广告素材主要卖什么点？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`meta.advertisers.search`](https://feedmcp.com/zh/apis/meta/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Meta 广告主搜索 | $0.006 |
| [`meta.ads.search`](https://feedmcp.com/zh/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Meta 广告搜索 | $0.006 |
| [`meta.advertisers.ads.list`](https://feedmcp.com/zh/apis/meta/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Meta 广告主的广告 | $0.006 |
| [`meta.ads.get`](https://feedmcp.com/zh/apis/meta/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Meta 广告详情 | $0.006 |
| [`meta.ads.transcript.get`](https://feedmcp.com/zh/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Meta 广告视频字幕 | $0.006 |
| [`google.advertisers.search`](https://feedmcp.com/zh/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google 广告主搜索 | $0.006 |
| [`google.advertisers.ads.list`](https://feedmcp.com/zh/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google 广告主的广告 | $0.006 |
| [`google.ads.get`](https://feedmcp.com/zh/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google 广告详情 | $0.006 |
| [`linkedin.ads.search`](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | LinkedIn 广告搜索 | $0.006 |
| [`linkedin.ads.get`](https://feedmcp.com/zh/apis/linkedin/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | LinkedIn 广告详情 | $0.006 |
| [`tiktok.ads.search`](https://feedmcp.com/zh/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 广告搜索 | $0.006 |
| [`tiktok.ads.get`](https://feedmcp.com/zh/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 广告详情 | $0.006 |

## 做法

1. 在各广告库按名字找到广告主再列出广告；或者按关键词搜整个品类。
2. 打开最相关的广告看完整文案、素材和投放时间，视频广告能转文字就转。
3. 按卖点和优惠分组，并注明投放时长（投得久的一般效果好）。

## 安装

- SKILL.md：[/.well-known/agent-skills/ad-library-research/SKILL.md](https://feedmcp.com/.well-known/agent-skills/ad-library-research/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「广告库调研」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/ad-library-research/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/ad-library-research/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/ad-library-research/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/ad-library-research/](https://feedmcp.com/zh/skills/ad-library-research/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
