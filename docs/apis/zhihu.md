---
title: "Zhihu Data API (2026): Search Questions & Answers, Full Text, Comments & Hot List | FeedMCP"
description: "10 public Zhihu API endpoints ($0.003/call each, no login): search questions & answers, read full answers, paginate comments & replies, list question answers and Zhihu Hot List. Failures free; $0.10 trial (33 calls)."
canonical: "https://feedmcp.com/apis/zhihu/"
---
[Data APIs](../apis.md) / Zhihu


# Zhihu data API

Call 10 public Zhihu endpoints over one unified REST API and hosted MCP server — covering posts, comments, accounts, search and trending from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No Zhihu account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 10 endpoints

### Posts (5)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Zhihu search](https://feedmcp.com/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search Zhihu answers and articles by keyword, with upvotes and comments | $0.003 |
| [Zhihu question](https://feedmcp.com/apis/zhihu/questions/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One question: title, description, topics, answers, followers, views and comments | $0.003 |
| [Zhihu question answers](https://feedmcp.com/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Answers to a question: full text, author, upvotes, comments and saves, default or newest order | $0.003 |
| [Zhihu answer](https://feedmcp.com/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One answer: full text, author, its question, and when it was posted and edited | $0.003 |
| [Zhihu user answers](https://feedmcp.com/apis/zhihu/users/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A user's answers, newest first, with upvotes and comments, page by page | $0.003 |

### Comments (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Zhihu answer comments](https://feedmcp.com/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Comments under an answer: text, time, commenter, likes and replies, page by page | $0.003 |
| [Zhihu comment replies](https://feedmcp.com/apis/zhihu/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Replies under one Zhihu comment: text, time, author and likes, page by page | $0.003 |

### Accounts (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Zhihu profile](https://feedmcp.com/apis/zhihu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A user: name, headline, avatar, badges, followers, answers, articles and upvotes received | $0.003 |
| [Zhihu account search](https://feedmcp.com/apis/zhihu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find Zhihu accounts by keyword: user token, name, headline, avatar, followers, upvotes, answers and articles, 20 a page | $0.003 |

### Trending (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Zhihu hot list](https://feedmcp.com/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The questions on the Zhihu hot list right now, with heat | $0.003 |

## A typical use and its bill

The first 100 comments under one Zhihu post: 20 a page, 5 pages, 5 × $0.003 = **$0.015**.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Zhihu MCP server guide](https://feedmcp.com/mcp/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What are people complaining about under this Zhihu post? Top 20 by likes."
- "How did this Zhihu account's last 10 posts do?"
- "What is trending on Zhihu right now?"

## Questions

### How much does the Zhihu API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Zhihu account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A question ID is the number after /question/, an answer ID the number after /answer/; a user is the token after /people/.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Zhihu?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Guide：Does Zhihu Have an API? Python Guide to Search Q&As, Read Full Answers & Comments (2026)](https://feedmcp.com/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can AI read Zhihu Q&As, Zhihu Hot List and Weibo trending posts & comments?](https://feedmcp.com/answers/can-ai-read-zhihu-and-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export top answers and comments for a Zhihu question?](https://feedmcp.com/answers/export-zhihu-answers-and-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [MediaCrawler keeps breaking or requiring login—what is a reliable API alternative?](https://feedmcp.com/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/zhihu/](https://feedmcp.com/apis/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
