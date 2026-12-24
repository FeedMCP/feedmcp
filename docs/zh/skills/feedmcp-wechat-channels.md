---
title: "视频号数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「视频号数据」Agent Skill：用户需要视频号的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-wechat-channels/"
---
# 视频号数据（Agent Skill）

FeedMCP 的「视频号数据」Agent Skill：用户需要视频号的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在视频号搜这个关键词
- 这个视频号博主最近发了什么？
- 这条视频号视频的评论

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`wechat_channels.users.get`](https://feedmcp.com/zh/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 视频号账号资料 | $0.03 |
| [`wechat_channels.users.videos.list`](https://feedmcp.com/zh/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 视频号账号的作品 | $0.03 |
| [`wechat_channels.videos.get`](https://feedmcp.com/zh/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 视频号作品详情 | $0.03 |
| [`wechat_channels.videos.comments.list`](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 视频号作品评论 | $0.03 |
| [`wechat_channels.videos.search`](https://feedmcp.com/zh/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 视频号视频搜索 | $0.03 |
| [`wechat_channels.videos.comments.replies.list`](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 视频号评论的回复 | $0.025 |
| [`wechat_channels.users.live_replays.list`](https://feedmcp.com/zh/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 视频号直播回放 | $0.09 |

## 做法

1. 先看用户给的是什么。账号用 v2_ 开头、@finder 结尾的视频号 ID；作品用纯数字的作品 ID（账号作品列表里的 id），或视频搜索结果里的 id（export/ 开头）
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-wechat-channels/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-wechat-channels/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「视频号数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-wechat-channels/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-wechat-channels/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-wechat-channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-wechat-channels/](https://feedmcp.com/zh/skills/feedmcp-wechat-channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
