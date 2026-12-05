---
title: "今日全网热搜榜：抖音、微博、B 站、知乎、快手、X | FeedMCP"
description: "免费看今日抖音、微博、B 站、知乎、快手与 X 热搜实时榜单，每天自动更新，可回溯近 90 天存档并导出 JSON/CSV。"
canonical: "https://feedmcp.com/zh/tools/hot-search/"
---
# 今日全网热搜榜与每日存档

免费看今日抖音、微博、B 站、知乎、快手与 X 热搜实时榜单，每天自动更新，可回溯近 90 天存档并导出 JSON/CSV。

## 涵盖 6 大平台实时热榜

- [抖音热搜榜](https://feedmcp.com/zh/tools/hot-search/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) — 抖音实时热点词、热度值、标签（新/热/沸）与每日历史存档。 (`douyin.trends.list`)
- [微博热搜榜](https://feedmcp.com/zh/tools/hot-search/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) — 微博实时热搜词、热度指数与每日完整榜单回溯。 (`weibo.trends.list`)
- [B 站热搜榜](https://feedmcp.com/zh/tools/hot-search/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) — 哔哩哔哩（B站）实时热门搜索词、热度与每日快照。 (`bilibili.trends.list`)
- [知乎热榜](https://feedmcp.com/zh/tools/hot-search/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) — 知乎实时高热度讨论问题与每日热榜存档。 (`zhihu.trends.list`)
- [快手热榜](https://feedmcp.com/zh/tools/hot-search/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) — 快手实时热点词、热度值与每日历史榜单。 (`kuaishou.trends.list`)
- [X (Twitter) 热门趋势](https://feedmcp.com/zh/tools/hot-search/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) — X（原 Twitter）美国区实时热门趋势话题与每日存档。 (`x.trends.list`)

## 用 API / MCP 自动拉取

- 免费实时快照接口：`GET https://api.feedmcp.com/v1/trends` 或 `GET https://api.feedmcp.com/v1/trends/douyin`
- 实时按需接口：`douyin.trends.list`、`weibo.trends.list`、`bilibili.trends.list`、`zhihu.trends.list`、`kuaishou.trends.list`、`x.trends.list`（X 每次 $0.009，其他榜单每次 $0.002，失败不收费）
- MCP 地址：`https://api.feedmcp.com/mcp`

## 常见问题

### 热搜榜多久更新一次？

系统每天北京时间 12:00 自动抓取一次抖音、微博、B 站、知乎、快手和 X 的公开热榜快照；如需实时数据，可直接通过 FeedMCP API 或 MCP 实时调用对应接口。

### 历史每日热搜存档会保留多久？

每个平台的每日热搜快照保留最近 90 天，每天都有独立的永久存档网址（例如 `/tools/hot-search/douyin/2026-11-21/`），方便复盘热点趋势与选题研究。

### 可以把热搜数据接入 AI Agent、飞书机器人或自动化脚本吗？

可以。点击页面上的「导出 JSON / CSV」可免费下载当前榜单；如需定时拉取或让 Claude / Cursor / Codex 自动分析热点，接入 FeedMCP MCP（`https://api.feedmcp.com/mcp`）或 REST API 即可，按次付费每次 $0.002 起。

---

网页版: https://feedmcp.com/zh/tools/hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools

---

> 在线文档：[https://feedmcp.com/zh/tools/hot-search/](https://feedmcp.com/zh/tools/hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
