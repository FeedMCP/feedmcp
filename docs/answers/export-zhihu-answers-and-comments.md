---
title: "How do I export top answers and comments for a Zhihu question? | FeedMCP"
description: "Call zhihu.questions.answers.list ($0.002/page) with a question ID to paginate answers and upvote counts, then zhihu.answers.comments.list ($0.002/page)…"
canonical: "https://feedmcp.com/answers/export-zhihu-answers-and-comments/"
---
[Answers](../answers.md)


# How do I export top answers and comments for a Zhihu question?

Call `zhihu.questions.answers.list` (**$0.002/page**) with a question ID to paginate answers and upvote counts, then `zhihu.answers.comments.list` (**$0.002/page**) for comments—no Zhihu cookies or `x-zse-96` signing required.

Start with `zhihu.posts.search` (**$0.002/page**) to discover relevant product questions, then batch-read top answers for competitive intelligence.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Zhihu question answers](https://feedmcp.com/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `zhihu.questions.answers.list` | $0.002 | Answers to a question: full text, author, upvotes, comments and saves, default or newest order |
| [Zhihu answer](https://feedmcp.com/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `zhihu.answers.get` | $0.002 | One answer: full text, author, its question, and when it was posted and edited |
| [Zhihu answer comments](https://feedmcp.com/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `zhihu.answers.comments.list` | $0.002 | Comments under an answer: text, time, commenter, likes and replies, page by page |
| [Zhihu search](https://feedmcp.com/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `zhihu.posts.search` | $0.002 | Search Zhihu answers and articles by keyword, with upvotes and comments |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Fetch the top 10 answers to this Zhihu question and extract buying criteria and pitfalls

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/zhihu/questions/answers/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.002"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.002 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### How do I export top answers and comments for a Zhihu question?

Call `zhihu.questions.answers.list` (**$0.002/page**) with a question ID to paginate answers and upvote counts, then `zhihu.answers.comments.list` (**$0.002/page**) for comments—no Zhihu cookies or `x-zse-96` signing required.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.002 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How can AI read Zhihu Q&As, Zhihu Hot List and Weibo trending posts & comments?](https://feedmcp.com/answers/can-ai-read-zhihu-and-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [MediaCrawler keeps breaking or requiring login—what is a reliable API alternative?](https://feedmcp.com/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I batch export Xiaohongshu comments and replies to CSV or Excel?](https://feedmcp.com/answers/export-xiaohongshu-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export a WeChat Official Account's article history and full text?](https://feedmcp.com/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Is there an API to get WeChat Official Account article reads, likes and shares?](https://feedmcp.com/answers/get-wechat-article-reads-likes-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/export-zhihu-answers-and-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
