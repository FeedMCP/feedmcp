---
title: "竞品内容监测 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「竞品内容监测」Agent Skill：用户点名竞品账号或品牌，想看他们最近发了什么、更新频率或表现最好的内容时，让 Claude、Codex、Cursor 等 AI 按步骤调用 13 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/competitor-monitoring/"
---
# 竞品内容监测（Agent Skill）

FeedMCP 的「竞品内容监测」Agent Skill：用户点名竞品账号或品牌，想看他们最近发了什么、更新频率或表现最好的内容时，让 Claude、Codex、Cursor 等 AI 按步骤调用 13 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 竞品这周在抖音和小红书发了什么？哪条爆了？
- 盯一下这几个账号最近的更新
- 对比我们和竞品账号最近 30 天的互动数据

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`douyin.users.videos.list`](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号的作品 | $0.003 |
| [`xiaohongshu.users.notes.list`](https://feedmcp.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书博主的笔记 | $0.03 |
| [`wechat_mp.accounts.articles.list`](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号历史文章 | $0.03 |
| [`wechat_channels.users.videos.list`](https://feedmcp.com/zh/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 视频号账号的作品 | $0.03 |
| [`weibo.users.posts.list`](https://feedmcp.com/zh/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博用户发的微博 | $0.003 |
| [`bilibili.users.videos.list`](https://feedmcp.com/zh/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站 UP 主的视频 | $0.003 |
| [`kuaishou.users.videos.list`](https://feedmcp.com/zh/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手账号的作品 | $0.03 |
| [`tiktok.users.videos.list`](https://feedmcp.com/zh/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 账号的视频 | $0.003 |
| [`youtube.channels.videos.list`](https://feedmcp.com/zh/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 频道的视频 | $0.003 |
| [`instagram.users.posts.list`](https://feedmcp.com/zh/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 账号的帖子 | $0.006 |
| [`x.users.posts.list`](https://feedmcp.com/zh/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 账号的帖子 | $0.003 |
| [`linkedin.companies.posts.list`](https://feedmcp.com/zh/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | LinkedIn 公司发的帖子 | $0.006 |
| [`facebook.pages.posts.list`](https://feedmcp.com/zh/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Facebook 主页的帖子 | $0.006 |

## 做法

1. 把每个账号解析成平台 ID；只有名字的话，先用该平台的用户搜索接口。
2. 用对应的作品/文章列表接口拉最近内容，每个账号先拉一页。
3. 只保留时间范围内的内容，算出每个账号的更新频率和互动中位数。
4. 明显高于账号自身中位数的标为爆款，总结有效的选题、形式和发布时间。

## 不写代码先试试

[免费在线工具 →](https://feedmcp.com/zh/tools/douyin-creator-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 安装

- SKILL.md：[/.well-known/agent-skills/competitor-monitoring/SKILL.md](https://feedmcp.com/.well-known/agent-skills/competitor-monitoring/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「竞品内容监测」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/competitor-monitoring/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/competitor-monitoring/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/competitor-monitoring/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/competitor-monitoring/](https://feedmcp.com/zh/skills/competitor-monitoring/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
