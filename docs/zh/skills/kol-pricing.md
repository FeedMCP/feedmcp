---
title: "达人报价与传播数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「达人报价与传播数据」Agent Skill：用户在评估抖音或小红书达人合作，想看报价、传播和受众数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 10 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/kol-pricing/"
---
# 达人报价与传播数据（Agent Skill）

FeedMCP 的「达人报价与传播数据」Agent Skill：用户在评估抖音或小红书达人合作，想看报价、传播和受众数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 10 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 这个抖音达人在星图上的报价是多少？
- 这个小红书博主蒲公英报价和历史数据
- 投这个达人大概能有多少播放？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`douyin.xingtu.creators.lookup`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号换星图 ID | $0.003 |
| [`douyin.xingtu.creators.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人资料 | $0.006 |
| [`douyin.xingtu.creators.rates.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人报价 | $0.06 |
| [`douyin.xingtu.creators.metrics`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人传播数据 | $0.006 |
| [`douyin.xingtu.creators.audience.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人观众画像 | $0.006 |
| [`douyin.xingtu.creators.costs.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人性价比 | $0.01 |
| [`xiaohongshu.pgy.creators.get`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英博主资料 | $0.06 |
| [`xiaohongshu.pgy.creators.metrics`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英博主数据概览 | $0.06 |
| [`xiaohongshu.pgy.creators.costs.history`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英博主每日数据 | $0.06 |
| [`xiaohongshu.pgy.creators.followers.get`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英博主粉丝画像 | $0.06 |

## 做法

1. 先把达人解析成星图/蒲公英的 ID（星图 lookup 可以直接传抖音主页链接）。
2. 拉报价，再拉预期播放、互动等传播指标。
3. 加上受众画像（年龄、性别、地域）判断和品牌是否匹配。
4. 用报价和预期播放估算千次播放成本。

## 安装

- SKILL.md：[/.well-known/agent-skills/kol-pricing/SKILL.md](https://feedmcp.com/.well-known/agent-skills/kol-pricing/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「达人报价与传播数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/kol-pricing/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/kol-pricing/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/kol-pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/kol-pricing/](https://feedmcp.com/zh/skills/kol-pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
