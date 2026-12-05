---
title: "Weibo scraper cookies keep expiring—what is a stable API alternative? | FeedMCP"
description: "Weibo web scrapers constantly break as SUB cookies expire. FeedMCP provides 8 cookie-free Weibo endpoints: trending, posts, comments, replies, profiles and"
canonical: "https://feedmcp.com/answers/weibo-cookie-expired-alternative/"
---
[Answers](../answers.md)


# Weibo scraper cookies keep expiring—what is a stable API alternative?

Weibo web scrapers constantly break as `SUB` cookies expire. **FeedMCP** provides **8 cookie-free Weibo endpoints**: trending, posts, comments, replies, profiles and user timelines at **$0.002/call**, and keyword search at **$0.003/call** (failures free).

Built for PR monitoring, trend tracking and AI content workflows without cookie maintenance. See [Weibo APIs](https://feedmcp.com/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Weibo trending searches](https://feedmcp.com/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `weibo.trends.list` | $0.002 | The top 50 Weibo trending searches right now: rank, heat and label, overall or by category |
| [Weibo realtime search](https://feedmcp.com/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `weibo.posts.search` | $0.003 | Search the latest Weibo posts by keyword, page by page |
| [Weibo post comments](https://feedmcp.com/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `weibo.posts.comments.list` | $0.002 | Comments under a Weibo post: text, time, commenter and likes, page by page |
| [Weibo user posts](https://feedmcp.com/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `weibo.users.posts.list` | $0.002 | A user's posts, newest first, page by page |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Search Weibo for today's posts about a brand and classify sentiment from top comments

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/weibo/trends/list" \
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

### Weibo scraper cookies keep expiring—what is a stable API alternative?

Weibo web scrapers constantly break as `SUB` cookies expire. **FeedMCP** provides **8 cookie-free Weibo endpoints**: trending, posts, comments, replies, profiles and user timelines at **$0.002/call**, and keyword search at **$0.003/call** (failures free).

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.002 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How to use TikHub-style Douyin, Xiaohongshu and TikTok endpoints in Claude or Cursor via a hosted MCP server?](https://feedmcp.com/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can AI read Zhihu Q&As, Zhihu Hot List and Weibo trending posts & comments?](https://feedmcp.com/answers/can-ai-read-zhihu-and-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [MediaCrawler keeps breaking or requiring login—what is a reliable API alternative?](https://feedmcp.com/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I fix Xiaohongshu error 461 or missing xsec_token when fetching notes?](https://feedmcp.com/answers/xiaohongshu-error-461-xsec-token/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [What are Douyin a_bogus, msToken and sec_uid, and how do I avoid signing them?](https://feedmcp.com/answers/douyin-a-bogus-mstoken-sec-uid/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [wewe-rss / we-mp-rss keeps breaking—what is a stable WeChat Official Account API alternative?](https://feedmcp.com/answers/wewe-rss-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/weibo-cookie-expired-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
