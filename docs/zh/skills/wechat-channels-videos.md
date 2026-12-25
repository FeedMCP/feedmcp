---
title: "视频号视频 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「视频号视频」Agent Skill：用户想看视频号的视频、博主或评论时，让 Claude、Codex、Cursor 等 AI 按步骤调用 6 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/wechat-channels-videos/"
---
# 视频号视频（Agent Skill）

FeedMCP 的「视频号视频」Agent Skill：用户想看视频号的视频、博主或评论时，让 Claude、Codex、Cursor 等 AI 按步骤调用 6 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在视频号搜一下这个关键词
- 这个视频号博主最近发了什么？
- 这条视频号视频的评论

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`wechat_channels.videos.search`](https://feedmcp.com/zh/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 视频号视频搜索 | $0.03 |
| [`wechat_channels.videos.get`](https://feedmcp.com/zh/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 视频号作品详情 | $0.03 |
| [`wechat_channels.users.get`](https://feedmcp.com/zh/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 视频号账号资料 | $0.03 |
| [`wechat_channels.users.videos.list`](https://feedmcp.com/zh/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 视频号账号的作品 | $0.03 |
| [`wechat_channels.videos.comments.list`](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 视频号作品评论 | $0.03 |
| [`wechat_channels.users.live_replays.list`](https://feedmcp.com/zh/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 视频号直播回放 | $0.09 |

## 做法

1. 按关键词搜视频，或从博主开始。
2. 拉视频详情和博主最近作品。
3. 需要看观众反应时拉评论。

## 不写代码先试试

[免费在线工具 →](https://feedmcp.com/zh/tools/wechat-channels-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 安装

- SKILL.md：[/.well-known/agent-skills/wechat-channels-videos/SKILL.md](https://feedmcp.com/.well-known/agent-skills/wechat-channels-videos/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「视频号视频」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/wechat-channels-videos/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/wechat-channels-videos/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/wechat-channels-videos/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/wechat-channels-videos/](https://feedmcp.com/zh/skills/wechat-channels-videos/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
