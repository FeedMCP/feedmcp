---
title: "TikTok 视频搜索 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「TikTok 视频搜索」Agent Skill：用户想按关键词搜 TikTok 视频，或看某个 TikTok 达人的作品时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/tiktok-video-search/"
---
# TikTok 视频搜索（Agent Skill）

FeedMCP 的「TikTok 视频搜索」Agent Skill：用户想按关键词搜 TikTok 视频，或看某个 TikTok 达人的作品时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在 TikTok 搜一下这个关键词的热门视频
- TikTok 上关于这个产品的视频有哪些？
- 这个 TikTok 达人最近的视频数据

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`tiktok.videos.search`](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 视频搜索 | $0.003 |
| [`tiktok.videos.get`](https://feedmcp.com/zh/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 视频详情 | $0.003 |
| [`tiktok.videos.comments.list`](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 视频评论 | $0.003 |
| [`tiktok.users.search`](https://feedmcp.com/zh/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 账号搜索 | $0.003 |
| [`tiktok.users.get`](https://feedmcp.com/zh/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 账号资料 | $0.003 |
| [`tiktok.users.videos.list`](https://feedmcp.com/zh/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 账号的视频 | $0.003 |
| [`tiktok.trends.list`](https://feedmcp.com/zh/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 热门搜索 | $0.003 |

## 做法

1. 按关键词搜视频，或从达人用户名开始。
2. 打开头部视频看播放、点赞、分享、收藏。
3. 值得研究的视频再拉评论或文字稿。

## 安装

- SKILL.md：[/.well-known/agent-skills/tiktok-video-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/tiktok-video-search/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「TikTok 视频搜索」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/tiktok-video-search/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/tiktok-video-search/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/tiktok-video-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/tiktok-video-search/](https://feedmcp.com/zh/skills/tiktok-video-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
