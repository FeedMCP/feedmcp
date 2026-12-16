---
title: "What is Xiaohongshu PGY (Pugongying) data, and is there an API for creator metrics? | FeedMCP"
description: "Xiaohongshu Pugongying (PGY) is Xiaohongshu's official creator collaboration platform. FeedMCP offers 15 PGY endpoints ($0.04/call each) covering creator…"
canonical: "https://feedmcp.com/answers/what-is-xiaohongshu-pgy-api/"
---
[Answers](../answers.md)


# What is Xiaohongshu PGY (Pugongying) data, and is there an API for creator metrics?

Xiaohongshu Pugongying (PGY) is Xiaohongshu's official creator collaboration platform. **FeedMCP offers 15 PGY endpoints** (**$0.04/call** each) covering creator search, metrics, note performance, historical costs, **follower demographics and quality**, similar bloggers, trending notes and **keyword indices/related terms**.

Vet creators before booking campaigns (follower quality, engagement consistency, keyword trends) on a pay-per-call basis without costly annual SaaS seats. See [Xiaohongshu APIs](https://feedmcp.com/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [PGY blogger search](https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.pgy.creators.search` | $0.06 | Find Xiaohongshu bloggers on PGY by note content or name: followers, picture and video rates, read and engagement medians, cost per read, video completion and follower growth, 20 a page |
| [PGY blogger overview](https://feedmcp.com/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.pgy.creators.metrics` | $0.06 | PGY’s core figures for a blogger: impression, read and engagement medians, expected CPM, CPE and cost per read for pictures and videos, 30-day follower growth and response rate |
| [PGY blogger follower quality](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.pgy.creators.followers.metrics` | $0.06 | A blogger’s followers over 30 days: gained, active, engaged, reading and paying followers, with rates |
| [PGY keyword overview](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.pgy.keywords.metrics` | $0.06 | A keyword on Xiaohongshu over 30 days: search index, notes, creators, impressions, reads and engagements, with change on the previous period |
| [PGY trending notes](https://feedmcp.com/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.pgy.notes.trending` | $0.06 | PGY’s content square boards (Xiaohongshu hot, product seeding, e-commerce, PGY collaborations and more), over the last 3–30 days, with reads, likes, saves and comments |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Check Xiaohongshu PGY keyword metrics and related terms for sunscreen, and find 5 creators with strong follower quality

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/xiaohongshu/pgy/creators/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.06"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.06 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### What is Xiaohongshu PGY (Pugongying) data, and is there an API for creator metrics?

Xiaohongshu Pugongying (PGY) is Xiaohongshu's official creator collaboration platform. **FeedMCP offers 15 PGY endpoints** (**$0.04/call** each) covering creator search, metrics, note performance, historical costs, **follower demographics and quality**, similar bloggers, trending notes and **keyword indices/related terms**.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.06 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How do I find low-follower viral notes and winning topics on Xiaohongshu with AI?](https://feedmcp.com/answers/find-low-follower-viral-notes-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Do Chanmama, Qiangua or Newrank have public APIs? What can developers & AI use instead?](https://feedmcp.com/answers/chanmama-qiangua-newrank-api-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/what-is-xiaohongshu-pgy-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
