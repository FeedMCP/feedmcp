---
title: "找达人 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「找达人」Agent Skill：用户想按品类、预算或受众找一批合作博主时，让 Claude、Codex、Cursor 等 AI 按步骤调用 10 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/influencer-search/"
---
# 找达人（Agent Skill）

FeedMCP 的「找达人」Agent Skill：用户想按品类、预算或受众找一批合作博主时，让 Claude、Codex、Cursor 等 AI 按步骤调用 10 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 美妆品类在抖音上该找哪些博主合作？
- 帮我找 10 个小红书母婴达人，粉丝 1 万到 10 万
- 有没有和这个博主相似的达人？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`douyin.xingtu.creators.search`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人搜索 | $0.006 |
| [`douyin.xingtu.creators.similar.list`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图相似达人 | $0.003 |
| [`xiaohongshu.pgy.creators.search`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英博主搜索 | $0.06 |
| [`xiaohongshu.pgy.creators.similar.list`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英相似博主 | $0.06 |
| [`douyin.users.search`](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号搜索 | $0.003 |
| [`xiaohongshu.users.search`](https://feedmcp.com/zh/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书账号搜索 | $0.03 |
| [`bilibili.users.search`](https://feedmcp.com/zh/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站账号搜索 | $0.003 |
| [`tiktok.users.search`](https://feedmcp.com/zh/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 账号搜索 | $0.003 |
| [`instagram.users.search`](https://feedmcp.com/zh/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 账号搜索 | $0.006 |
| [`youtube.channels.search`](https://feedmcp.com/zh/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 频道搜索 | $0.003 |

## 做法

1. 抖音和小红书的商单，先搜星图和蒲公英，这两个带报价和受众数据。
2. 其他平台用品类关键词做用户搜索，再拉资料。
3. 按粉丝区间和近期互动筛选，去掉很久没更新的账号。
4. 给出候选清单，附粉丝数、互动、内容方向和（能拿到的）报价。

## 安装

- SKILL.md：[/.well-known/agent-skills/influencer-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/influencer-search/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「找达人」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/influencer-search/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/influencer-search/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/influencer-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/influencer-search/](https://feedmcp.com/zh/skills/influencer-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
