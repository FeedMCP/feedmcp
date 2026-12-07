---
title: "今日B 站热搜榜（实时榜单 + 90 天每日历史存档）| FeedMCP"
description: "今日B 站热搜榜完整排名与热度值，每天自动更新；可回溯近 90 天每日存档，免费导出 JSON/CSV，也可通过 API/MCP 获取。"
canonical: "https://feedmcp.com/zh/tools/hot-search/bilibili/"
---
# 今日B 站热搜榜

今日B 站热搜榜完整排名与热度值，每天自动更新；可回溯近 90 天每日存档，免费导出 JSON/CSV，也可通过 API/MCP 获取。

## 同源接口与文档

- 实时快照 JSON: `GET https://api.feedmcp.com/v1/trends/bilibili`

- 按需实时接口文档: [bilibili.trends.list](https://feedmcp.com/zh/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)

- 全部热搜聚合页: [今日全网热搜榜](https://feedmcp.com/zh/tools/hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)

## 常见问题

### 热搜榜多久更新一次？

系统每天北京时间 12:00 自动抓取一次抖音、微博、B 站、知乎、快手和 X 的公开热榜快照；如需实时数据，可直接通过 FeedMCP API 或 MCP 实时调用对应接口。

### 历史每日热搜存档会保留多久？

每个平台的每日热搜快照保留最近 90 天，每天都有独立的永久存档网址（例如 `/tools/hot-search/douyin/2026-11-21/`），方便复盘热点趋势与选题研究。

### 可以把热搜数据接入 AI Agent、飞书机器人或自动化脚本吗？

可以。点击页面上的「导出 JSON / CSV」可免费下载当前榜单；如需定时拉取或让 Claude / Cursor / Codex 自动分析热点，接入 FeedMCP MCP（`https://api.feedmcp.com/mcp`）或 REST API 即可，按次付费每次 $0.002 起。

---

网页版: https://feedmcp.com/zh/tools/hot-search/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools

---

> 在线文档：[https://feedmcp.com/zh/tools/hot-search/bilibili/](https://feedmcp.com/zh/tools/hot-search/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
