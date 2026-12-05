---
title: "Hot Search Today: Douyin, Weibo, Bilibili, Zhihu & X | FeedMCP"
description: "Free live trending lists from Douyin, Weibo, Bilibili, Zhihu, Kuaishou and X, updated daily, with 90-day archives and JSON/CSV export."
canonical: "https://feedmcp.com/tools/hot-search/"
---
# Hot Search Today & Daily Archives

Free live trending lists from Douyin, Weibo, Bilibili, Zhihu, Kuaishou and X, updated daily, with 90-day archives and JSON/CSV export.

## 6 Live Trending Boards

- [Douyin Hot Search](https://feedmcp.com/tools/hot-search/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) — Live Douyin (Chinese TikTok) trending topics, heat scores, badges and daily archives. (`douyin.trends.list`)
- [Weibo Hot Search](https://feedmcp.com/tools/hot-search/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) — Live Sina Weibo hot search terms, heat indices and daily historical archives. (`weibo.trends.list`)
- [Bilibili Hot Search](https://feedmcp.com/tools/hot-search/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) — Live Bilibili trending searches, heat scores and daily archive snapshots. (`bilibili.trends.list`)
- [Zhihu Hot List](https://feedmcp.com/tools/hot-search/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) — Live Zhihu top trending questions, heat scores and daily archives. (`zhihu.trends.list`)
- [Kuaishou Trending](https://feedmcp.com/tools/hot-search/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) — Live Kuaishou trending topics, heat scores and daily archive snapshots. (`kuaishou.trends.list`)
- [X (Twitter) Trends](https://feedmcp.com/tools/hot-search/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) — Live X (Twitter) US trending topics and daily historical archive snapshots. (`x.trends.list`)

## Programmatic Access via API & MCP

- Free snapshot JSON: `GET https://api.feedmcp.com/v1/trends` or `GET https://api.feedmcp.com/v1/trends/douyin`
- Live on-demand endpoints: `douyin.trends.list`, `weibo.trends.list`, `bilibili.trends.list`, `zhihu.trends.list`, `kuaishou.trends.list`, `x.trends.list` (X costs $0.009/call, other boards cost $0.002/call, failed calls are free)
- MCP endpoint: `https://api.feedmcp.com/mcp`

## FAQ

### How often are the hot search boards updated?

Snapshots are taken automatically once a day at 04:00 UTC across Douyin, Weibo, Bilibili, Zhihu, Kuaishou and X. For real-time on-demand queries, call the corresponding FeedMCP API or MCP endpoint directly.

### How long are daily hot search archives kept?

Each platform keeps 90 days of daily archive snapshots with permanent URLs (for example `/tools/hot-search/douyin/2026-11-21/`), useful for trend research and content planning.

### Can I connect this trending data to an AI agent or automated workflow?

Yes. Export JSON or CSV right from this page for free, or connect your agent/script to FeedMCP MCP (`https://api.feedmcp.com/mcp`) or REST API starting at $0.002 per call.

---

HTML version: https://feedmcp.com/tools/hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools

---

> Live page: [https://feedmcp.com/tools/hot-search/](https://feedmcp.com/tools/hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
