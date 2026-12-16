---
title: "How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server? | FeedMCP"
description: "Any AI agent supporting Streamable HTTP MCP or Agent Skills—including OpenClaw, Google Antigravity, Windsurf, Claude Code, Cursor, Codex, Pi and Hermes…"
canonical: "https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/"
---
[Answers](../answers.md)


# How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?

Any AI agent supporting **Streamable HTTP MCP** or **Agent Skills**—including **OpenClaw, Google Antigravity, Windsurf, Claude Code, Cursor, Codex, Pi and Hermes Agent**—can connect directly to `https://api.feedmcp.com/mcp` with `Authorization: Bearer $FEEDMCP_API_KEY`, or self-configure by reading `https://feedmcp.com/agents.md`.

Agents that support `SKILL.md` discovery (Claude Code, OpenClaw, Antigravity) can also ingest `https://feedmcp.com/.well-known/agent-skills/feedmcp/SKILL.md` or use the `npx feedmcp` CLI. Use free `find` and `describe` tools before running paid calls. See [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) for per-client config snippets.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Douyin trending list](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.trends.list` | $0.003 | The Douyin trending list right now: rank, heat and label |
| [Xiaohongshu note search](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.search` | $0.04 ($0.05 / $0.07 / $0.09 / $0.10 / $0.12 on automatic fallback) | Search notes by keyword, ordered by relevance, newest or most liked, within a time range |
| [WeChat article full text](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat_mp.articles.get` | $0.03 ($0.05 / $0.06 / $0.08 on automatic fallback) | One WeChat article: title, account, author, publish time, cover, digest and body text |
| [X trends](https://feedmcp.com/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.trends.list` | $0.01 | Up to 10 current X trends for a country (or worldwide), ordered by rank |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Read https://feedmcp.com/agents.md, set up FeedMCP in this agent, and verify with a free catalog search

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/douyin/trends/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.003"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.003 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?

Any AI agent supporting **Streamable HTTP MCP** or **Agent Skills**—including **OpenClaw, Google Antigravity, Windsurf, Claude Code, Cursor, Codex, Pi and Hermes Agent**—can connect directly to `https://api.feedmcp.com/mcp` with `Authorization: Bearer $FEEDMCP_API_KEY`, or self-configure by reading `https://feedmcp.com/agents.md`.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.003 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Do Chanmama, Qiangua or Newrank have public APIs? What can developers & AI use instead?](https://feedmcp.com/answers/chanmama-qiangua-newrank-api-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [No API Key Needed: Connect ChatGPT or Claude to Xiaohongshu & Douyin via OAuth MCP (2026)](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
