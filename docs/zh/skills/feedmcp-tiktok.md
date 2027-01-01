---
title: "TikTok数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「TikTok数据」Agent Skill：用户需要TikTok的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 19 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-tiktok/"
---
# TikTok数据（Agent Skill）

FeedMCP 的「TikTok数据」Agent Skill：用户需要TikTok的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 19 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 查一下这个 TikTok 达人的数据
- TikTok Shop 上这个商品卖得怎么样？
- TikTok Shop 马来西亚站现在什么卖得最好？
- 在 TikTok 广告库搜这个品牌

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`tiktok.videos.search`](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 视频搜索 | $0.003 |
| [`tiktok.videos.get`](https://feedmcp.com/zh/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 视频详情 | $0.003 |
| [`tiktok.videos.comments.list`](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 视频评论 | $0.003 |
| [`tiktok.users.get`](https://feedmcp.com/zh/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 账号资料 | $0.003 |
| [`tiktok.users.videos.list`](https://feedmcp.com/zh/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 账号的视频 | $0.003 |
| [`tiktok.trends.list`](https://feedmcp.com/zh/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 热门搜索 | $0.003 |
| [`tiktok.ads.search`](https://feedmcp.com/zh/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 广告搜索 | $0.006 |
| [`tiktok.ads.get`](https://feedmcp.com/zh/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 广告详情 | $0.006 |
| [`tiktok.shop.products.search`](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok Shop 商品搜索 | $0.006 |
| [`tiktok.shop.products.get`](https://feedmcp.com/zh/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok Shop 商品详情 | $0.006 |
| [`tiktok.shop.products.reviews.list`](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok Shop 商品评价 | $0.006 |
| [`tiktok.shop.sellers.products.list`](https://feedmcp.com/zh/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok Shop 店铺的商品 | $0.006 |
| [`tiktok.shop.bestsellers.list`](https://feedmcp.com/zh/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok Shop 热销榜 | $0.003 |
| [`tiktok.shop.categories.products.list`](https://feedmcp.com/zh/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok Shop 类目商品 | $0.003 |
| [`tiktok.shop.categories.list`](https://feedmcp.com/zh/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok Shop 类目表 | $0.003 |
| [`tiktok.shop.creators.get`](https://feedmcp.com/zh/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok Shop 带货达人 | $0.003 |
| [`tiktok.videos.comments.replies.list`](https://feedmcp.com/zh/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 评论的回复 | $0.003 |
| [`tiktok.users.search`](https://feedmcp.com/zh/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 账号搜索 | $0.003 |
| [`tiktok.videos.transcript.get`](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 视频字幕 | $0.006 |

## 做法

1. 先看用户给的是什么。视频 ID 是视频链接 /video/ 后面的数字；账号用用户名（@ 后面那一串，不带 @）；TikTok Shop 商品用商品链接 /pdp/ 后面的数字，店铺用商品里的 shop.id
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-tiktok/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-tiktok/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「TikTok数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-tiktok/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-tiktok/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-tiktok/](https://feedmcp.com/zh/skills/feedmcp-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
