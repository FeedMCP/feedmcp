---
title: "Bilibili Comment Exporter (Free): Export Video Comments to CSV / Excel | FeedMCP"
description: "Paste a Bilibili video URL, b23.tv link or BV ID to export the top 20 comments free (author, text, time, likes, reply count) as CSV, Excel, Markdown or an AI prompt. Full export costs $0.003 per page, failures free."
canonical: "https://feedmcp.com/tools/bilibili-comment-export/"
---
# Bilibili Comment Exporter (Free)

Paste a Bilibili video URL, b23.tv link or BV ID to export the top 20 comments free (author, text, time, likes, reply count) as CSV, Excel, Markdown or an AI prompt. Full export costs $0.003 per page, failures free.

## What you can do

- **Export the top 20 comments without login or cookies**: supports `bilibili.com/video/BV...`, `b23.tv` share links and BV IDs; 3 free runs/day per network, 24h cache hits do not count
- **Sort audience feedback**: sort by most liked, most replies or latest to spot top questions and complaints
- **Export formats & AI analysis**: download CSV, Excel, Markdown, or copy straight into an AI prompt
- **Export all comments and replies**: sign in and choose a number or All in the console ($0.003/page, failures free); for many videos, run the open-source CLI [bilibili-comments-export](https://github.com/FeedMCP/bilibili-comments-export)

## Powered by FeedMCP API

- [Bilibili video comments API](https://feedmcp.com/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)（$0.003/page）

- [Bilibili comment replies API](https://feedmcp.com/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)（$0.003/page）

- [Open-source bulk CLI: FeedMCP/bilibili-comments-export](https://github.com/FeedMCP/bilibili-comments-export)

- [Bilibili Hot Search Today (Free)](https://feedmcp.com/tools/hot-search/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)

## FAQ

### Can I export Bilibili video comments without logging in or cookies?

Yes. No Bilibili login, SESSDATA cookie, WBI signature or browser extension required. Paste a bilibili.com/video/BV... URL, a b23.tv share link or a BV ID to export the first 20 top-level comments free.

### How much does exporting all comments and replies cost?

The comments endpoint costs $0.003 per page (about 20 top-level comments) and nested replies cost $0.003 per page; failed calls are free. Exporting 1,000 comments (~50 pages) is about $0.15. Sign-up includes $0.10 credit with no card required, and works with the open-source CLI tool bilibili-comments-export.

### Which fields and file formats are supported?

Includes timestamp, commenter name, comment text, likes, reply count and comment ID. Export to CSV (Excel-safe UTF-8), Excel (.xls), Markdown, or copy a ready-made AI prompt to summarize audience feedback.

### What is the free daily quota? Do repeat lookups count?

Each network gets 3 free exports per day without signing in. Videos already fetched within 24 hours are served from cache and do not consume your quota. To export every comment and reply of one video, sign in and run it in the console. For a list of BV IDs, use the open-source CLI script.

---

HTML version: https://feedmcp.com/tools/bilibili-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools

---

> Live page: [https://feedmcp.com/tools/bilibili-comment-export/](https://feedmcp.com/tools/bilibili-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
