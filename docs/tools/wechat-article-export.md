---
title: "WeChat Official Account Article Exporter (Markdown) & Read Count Lookup | FeedMCP"
description: "Paste a WeChat Official Account article link to inspect reads, likes, wows, shares, collects and engagement ratios, or export clean Markdown for AI and Obsidian. Supports batch historical export."
canonical: "https://feedmcp.com/tools/wechat-article-export/"
---
# WeChat Article Markdown Exporter & Read Count Lookup

Paste a WeChat Official Account article link to inspect reads, likes, wows, shares, collects and engagement ratios, or export clean Markdown for AI and Obsidian. Supports batch historical export.

## Features

- **6-metric read & engagement check**: Reads, likes, wows, shares, collects and comments plus like/wow ratio health tags (`wechat_mp.articles.stats`, **$0.03/article**)
- **Clean Markdown export**: Download `.md`/`.txt` or copy directly for ChatGPT, Claude and Obsidian (`wechat_mp.articles.get`, **$0.03/article**)
- **Free guest preview**: 2 free lookups/day per network; 24h cache hits don't count
- **Batch historical export**: Pull full account history via API (`wechat_mp.accounts.articles.list`, **$0.03/page**) or our open-source CLI [FeedMCP/wechat-article-export](https://github.com/FeedMCP/wechat-article-export)

## Underlying API endpoints

- [WeChat article stats API](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)（$0.03/篇）

- [WeChat article full text API](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)（$0.03/篇）

- [WeChat account articles list API](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)（$0.03/页）

## FAQ

### What metrics can I inspect and how do they help spot fake reads?

This tool calls wechat_mp.articles.stats for 6 metrics (reads, likes, wows, shares, collects, comments) and calculates like rate, wow rate and share/collect ratios to help marketers flag abnormal traffic.

### Does Markdown export preserve headings and work with Obsidian / ChatGPT?

Yes. It strips noisy banners and footer cards while keeping title, account metadata, headings, lists and body paragraphs—ready for Obsidian, Notion or pasting into ChatGPT / Claude.

### Is there a free no-login limit and how does pricing work after?

Guest users get 2 free lookups per day per network (cached articles within 24h do not count). Signed-in lookups cost $0.03/article for stats, $0.03/article for full text, and $0.03/page for historical lists ($0.10 free sign-up credit; failures free).

### How do I batch-export hundreds of historical articles from one Official Account?

Open Data export in the console, select WeChat history and confirm your budget. The optional CLI is on GitHub at FeedMCP/wechat-article-export. It resolves account names automatically, exports Excel/CSV and Markdown with optional read counts, and supports resume without WeChat login or cookies.

---

HTML version: https://feedmcp.com/tools/wechat-article-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools

---

> Live page: [https://feedmcp.com/tools/wechat-article-export/](https://feedmcp.com/tools/wechat-article-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
