---
title: "What is Douyin Xingtu data, and is there an API for creator rates and audience profiles? | FeedMCP"
description: "Douyin Xingtu is Douyin's official creator marketplace. FeedMCP provides 12 Xingtu endpoints: account-to-Xingtu ID lookup ($0.002), creator…"
canonical: "https://feedmcp.com/answers/what-is-douyin-xingtu-api/"
---
[Answers](../answers.md)


# What is Douyin Xingtu data, and is there an API for creator rates and audience profiles?

Douyin Xingtu is Douyin's official creator marketplace. **FeedMCP provides 12 Xingtu endpoints**: account-to-Xingtu ID lookup (**$0.002**), creator search/profile/audience/performance/content mix/video reports (**$0.004**), cost-efficiency metrics (**$0.006**) and **creator rate cards (`$0.04`)**, billed per call.

Brands and agencies can wire these endpoints into an AI agent to shortlist creators, inspect audience demographics and pull rate cards on demand. See [Douyin APIs](https://feedmcp.com/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Douyin account to Xingtu ID](https://feedmcp.com/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.xingtu.creators.lookup` | $0.002 | Look up a Douyin account's Xingtu creator ID by its sec_user_id or profile link; every Xingtu endpoint takes that ID |
| [Xingtu creator search](https://feedmcp.com/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.xingtu.creators.search` | $0.004 | Search Xingtu creators by name or content: followers, rates, expected views, interaction and completion rates, CPM and star index, 20 a page, with follower filters |
| [Xingtu creator rates](https://feedmcp.com/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.xingtu.creators.rates.get` | $0.04 | What a creator charges on Xingtu for each kind of work (integrated, custom, short drama, co-creation), with list price and settlement, in CNY |
| [Xingtu creator viewer profile](https://feedmcp.com/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.xingtu.creators.audience.get` | $0.004 | Who watches a creator's videos: gender, age, region, city tier, device, interests and consumer groups |
| [Xingtu creator cost estimate](https://feedmcp.com/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.xingtu.creators.costs.get` | $0.006 | Xingtu's estimated views, CPM and CPE for a creator (21-60s and 60s+ videos, CNY) |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Look up this Douyin creator's Xingtu profile, audience demographics and rate card

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/douyin/xingtu/creators/lookup" \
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

### What is Douyin Xingtu data, and is there an API for creator rates and audience profiles?

Douyin Xingtu is Douyin's official creator marketplace. **FeedMCP provides 12 Xingtu endpoints**: account-to-Xingtu ID lookup (**$0.002**), creator search/profile/audience/performance/content mix/video reports (**$0.004**), cost-efficiency metrics (**$0.006**) and **creator rate cards (`$0.04`)**, billed per call.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.002 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How can I query Douyin Ocean Engine (Juliang Suanshu) keyword index & audience data via API?](https://feedmcp.com/answers/ocean-engine-douyin-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Do Chanmama, Qiangua or Newrank have public APIs? What can developers & AI use instead?](https://feedmcp.com/answers/chanmama-qiangua-newrank-api-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/what-is-douyin-xingtu-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
