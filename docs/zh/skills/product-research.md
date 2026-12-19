---
title: "选品与买家反馈 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「选品与买家反馈」Agent Skill：用户在选品，或想看某个商品的真实买家反馈时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/product-research/"
---
# 选品与买家反馈（Agent Skill）

FeedMCP 的「选品与买家反馈」Agent Skill：用户在选品，或想看某个商品的真实买家反馈时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。

## 用户会这样问

- TikTok Shop 上这个品类什么卖得好？
- 这个商品的买家评价都在说什么？
- 小红书上大家怎么评价这款产品？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`tiktok.shop.products.search`](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok Shop 商品搜索 | $0.006 |
| [`tiktok.shop.products.get`](https://feedmcp.com/zh/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok Shop 商品详情 | $0.006 |
| [`tiktok.shop.products.reviews.list`](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok Shop 商品评价 | $0.006 |
| [`tiktok.shop.sellers.products.list`](https://feedmcp.com/zh/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok Shop 店铺的商品 | $0.006 |
| [`xiaohongshu.notes.search`](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书笔记搜索 | $0.04 |
| [`xiaohongshu.notes.comments.list`](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书笔记评论 | $0.03 |
| [`douyin.videos.search`](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音视频搜索 | $0.03 |

## 做法

1. 按关键词搜商品，对比价格、销量和评分。
2. 入围的商品拉评价，把差评和好评分组。
3. 再到小红书、抖音搜一下，看店铺之外大家怎么聊这个产品。

## 安装

- SKILL.md：[/.well-known/agent-skills/product-research/SKILL.md](https://feedmcp.com/.well-known/agent-skills/product-research/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「选品与买家反馈」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/product-research/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/product-research/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/product-research/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/product-research/](https://feedmcp.com/zh/skills/product-research/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
