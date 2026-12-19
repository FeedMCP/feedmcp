---
title: "抖音视频详情 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「抖音视频详情」Agent Skill：用户给出抖音视频链接或分享口令，想要数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 1 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/douyin-video-detail/"
---
# 抖音视频详情（Agent Skill）

FeedMCP 的「抖音视频详情」Agent Skill：用户给出抖音视频链接或分享口令，想要数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 1 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 这条抖音视频的点赞、评论、分享是多少？
- 解析一下这个抖音分享链接
- 这条视频是什么时候发的、多长？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`douyin.videos.get`](https://feedmcp.com/zh/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音作品详情 | $0.003 |

## 做法

1. 直接传链接、短链或分享口令，会自动提取视频 ID。
2. 返回文案、作者、发布时间、时长和各项数据。

## 安装

- SKILL.md：[/.well-known/agent-skills/douyin-video-detail/SKILL.md](https://feedmcp.com/.well-known/agent-skills/douyin-video-detail/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「抖音视频详情」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/douyin-video-detail/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/douyin-video-detail/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/douyin-video-detail/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/douyin-video-detail/](https://feedmcp.com/zh/skills/douyin-video-detail/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
