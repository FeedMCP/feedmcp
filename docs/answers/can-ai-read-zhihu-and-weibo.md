---
title: "How can AI read Zhihu Q&As, Zhihu Hot List and Weibo trending posts & comments? | FeedMCP"
description: "FeedMCP exposes 10 Zhihu endpoints (all $0.002/call) and 8 Weibo endpoints ($0.002/call, search $0.003/call) behind one API key and unified schema, letting"
canonical: "https://feedmcp.com/answers/can-ai-read-zhihu-and-weibo/"
---
[Answers](../answers.md)


# How can AI read Zhihu Q&As, Zhihu Hot List and Weibo trending posts & comments?

FeedMCP exposes **10 Zhihu endpoints** (all **$0.002/call**) and **8 Weibo endpoints** (**$0.002/call**, search **$0.003/call**) behind one API key and unified schema, letting AI track Zhihu discussions and Weibo real-time trends together.

Combine Zhihu's in-depth buying discussions with Weibo's real-time public sentiment monitoring in one MCP workflow for pennies a day. See [Zhihu APIs](https://feedmcp.com/apis/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) and [Weibo APIs](https://feedmcp.com/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Zhihu hot list](https://feedmcp.com/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `zhihu.trends.list` | $0.002 | The questions on the Zhihu hot list right now, with heat |
| [Zhihu question answers](https://feedmcp.com/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `zhihu.questions.answers.list` | $0.002 | Answers to a question: full text, author, upvotes, comments and saves, default or newest order |
| [Weibo trending searches](https://feedmcp.com/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `weibo.trends.list` | $0.002 | The top 50 Weibo trending searches right now: rank, heat and label, overall or by category |
| [Weibo realtime search](https://feedmcp.com/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `weibo.posts.search` | $0.003 | Search the latest Weibo posts by keyword, page by page |
| [Weibo post comments](https://feedmcp.com/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `weibo.posts.comments.list` | $0.002 | Comments under a Weibo post: text, time, commenter and likes, page by page |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Compare today's top 10 Weibo and Zhihu trending topics and fetch a top answer on an overlapping topic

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

### How can AI read Zhihu Q&As, Zhihu Hot List and Weibo trending posts & comments?

FeedMCP exposes **10 Zhihu endpoints** (all **$0.002/call**) and **8 Weibo endpoints** (**$0.002/call**, search **$0.003/call**) behind one API key and unified schema, letting AI track Zhihu discussions and Weibo real-time trends together.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.002 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How to use TikHub-style Douyin, Xiaohongshu and TikTok endpoints in Claude or Cursor via a hosted MCP server?](https://feedmcp.com/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Can ChatGPT read Xiaohongshu (RedNote) notes and comments?](https://feedmcp.com/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I let Claude or Cursor read Xiaohongshu notes, comments and PGY data?](https://feedmcp.com/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can an AI agent read Douyin videos, comments, trends and Xingtu data?](https://feedmcp.com/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I let AI read WeChat Official Account articles, read counts and comments?](https://feedmcp.com/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/can-ai-read-zhihu-and-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
