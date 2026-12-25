---
title: "Zhihu Answer Exporter (Free): Export Full Answers to Excel / Markdown | FeedMCP"
description: "Paste a Zhihu question link and export the top 20 answers free: full text, author, upvotes, comments and saves, as Excel, CSV or Markdown. No Zhihu login. Sign in to fetch the 20 newest answers as well at $0.003 per call; failed calls are free."
canonical: "https://feedmcp.com/tools/zhihu-answer-export/"
---
# Zhihu Answer Export (Free)

Paste a Zhihu question link and export the top 20 answers free: full text, author, upvotes, comments and saves, as Excel, CSV or Markdown. No Zhihu login. Sign in to fetch the 20 newest answers as well at $0.003 per call; failed calls are free.

Free: the top 20 answers in full. 3 free runs a day per network; anything fetched in the last 24 hours is not counted again.

## What people use it for

- **Read a question fast**: hand the top 20 full answers to an AI and ask for a comparison of views
- **Writing research**: keep the structure and examples of top answers as Markdown
- **Check reputation**: on “how is product X” questions, sort by upvotes to see which view people back

## Where to copy the link

Open the question on Zhihu and copy the link starting with zhihu.com/question/. A link copied from a single answer (with /answer/ in it) also works; the tool finds the question it belongs to.

## Columns in the export

| Column | What it is |
| --- | --- |
| Time | UTC on this page |
| Author | Zhihu display name |
| Answer | Complete text; the table shows the opening and the file has all of it |
| Upvotes, Comments, Saves | Engagement on the answer |
| Link | Address of the answer |

## Get the 20 newest answers, or carry on after the free runs

Choose Latest in the console to fetch the 20 newest answers at $0.003 per call. Sign-up includes $0.10, enough for 33 calls, no card needed.

## Related endpoints and tools

- [Zhihu question answers](https://feedmcp.com/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.003 per page)
- [Zhihu answer comments](https://feedmcp.com/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.003 per page)
- [Zhihu keyword search](https://feedmcp.com/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.003 per page)
- [Zhihu hot list and 90-day history (free)](https://feedmcp.com/tools/hot-search/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
- [All online tools](https://feedmcp.com/tools/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)

## FAQ

### How do I export Zhihu answers to Excel or Markdown?

Paste the question link above, click the export button, then download Excel, CSV or Markdown. The file has the full text of each answer with its author, upvotes, comments and saves.

### How many answers can I export from one question?

Twenty in each order: the top 20 by default order and the 20 newest, up to 40 in total. The free web export covers the top 20; the newest are in the console at $0.003 per call.

### Do I need a Zhihu account?

No. Paste a link; there is nothing to install and no cookie to share. It covers public answers to public questions and does not include paid content.

### Can I export the comments under an answer?

Yes, through the API: pass the answer ID to the Zhihu answer comments endpoint at $0.003 per page. The answer ID is the number after /answer/ in its link.

---

HTML version: https://feedmcp.com/tools/zhihu-answer-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools

---

> Live page: [https://feedmcp.com/tools/zhihu-answer-export/](https://feedmcp.com/tools/zhihu-answer-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
