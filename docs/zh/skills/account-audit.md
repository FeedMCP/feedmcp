---
title: "账号体检 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「账号体检」Agent Skill：用户给出一个账号，想看粉丝、更新节奏和互动情况的整体体检时，让 Claude、Codex、Cursor 等 AI 按步骤调用 13 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/account-audit/"
---
# 账号体检（Agent Skill）

FeedMCP 的「账号体检」Agent Skill：用户给出一个账号，想看粉丝、更新节奏和互动情况的整体体检时，让 Claude、Codex、Cursor 等 AI 按步骤调用 13 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 这个博主做得怎么样？粉丝、更新频率、互动率帮我看一下
- 这个账号的数据是不是刷的？
- 给这个公众号做个体检

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`douyin.users.get`](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号资料 | $0.003 |
| [`douyin.users.videos.list`](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号的作品 | $0.003 |
| [`xiaohongshu.users.get`](https://feedmcp.com/zh/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书博主资料 | $0.03 |
| [`xiaohongshu.users.notes.list`](https://feedmcp.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书博主的笔记 | $0.03 |
| [`wechat_mp.accounts.get`](https://feedmcp.com/zh/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号资料 | $0.03 |
| [`wechat_mp.accounts.articles.list`](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号历史文章 | $0.03 |
| [`wechat_mp.articles.stats`](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号文章阅读数和互动 | $0.03 |
| [`bilibili.users.get`](https://feedmcp.com/zh/apis/bilibili/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站 UP 主资料 | $0.003 |
| [`weibo.users.get`](https://feedmcp.com/zh/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博用户资料 | $0.003 |
| [`tiktok.users.get`](https://feedmcp.com/zh/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 账号资料 | $0.003 |
| [`youtube.channels.get`](https://feedmcp.com/zh/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 频道资料 | $0.003 |
| [`instagram.users.get`](https://feedmcp.com/zh/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 账号资料 | $0.003 |
| [`x.users.get`](https://feedmcp.com/zh/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 账号资料 | $0.003 |

## 做法

1. 先拉账号资料拿粉丝数和简介，再拉一到两页最近作品。
2. 算出更新频率、点赞/评论/分享的中位数和波动，以及相对粉丝数的互动率。
3. 找异常信号：点赞和评论严重不成比例、突然暴涨、评论质量很低等。
4. 总结优势、短板，并给出两三条具体建议。

## 安装

- SKILL.md：[/.well-known/agent-skills/account-audit/SKILL.md](https://feedmcp.com/.well-known/agent-skills/account-audit/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「账号体检」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/account-audit/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/account-audit/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/account-audit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/account-audit/](https://feedmcp.com/zh/skills/account-audit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
