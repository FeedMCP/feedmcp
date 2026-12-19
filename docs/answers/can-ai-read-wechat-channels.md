---
title: "Is there an API or MCP server to read WeChat Channels videos, comments and live replays? | FeedMCP"
description: "Yes. FeedMCP provides 7 public WeChat Channels endpoints: video search, account profiles, account video lists, video details and comments ($0.03/call),…"
canonical: "https://feedmcp.com/answers/can-ai-read-wechat-channels/"
---
[Answers](../answers.md)


# Is there an API or MCP server to read WeChat Channels videos, comments and live replays?

Yes. FeedMCP provides **7 public WeChat Channels endpoints**: video search, account profiles, account video lists, video details and comments (**$0.03/call**), comment replies (**$0.025/call**) and live replay lists (**$0.09/call**), accessible over both REST API and MCP.

WeChat Channels does not offer an open public search API for general developers. With FeedMCP you can discover channels via `wechat.accounts.search` or `wechat_channels.videos.search`, then inspect video performance and comments via MCP or REST. See [WeChat Channels APIs](https://feedmcp.com/apis/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [WeChat Channels video search](https://feedmcp.com/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat_channels.videos.search` | $0.03 ($0.11 on automatic fallback) | Search WeChat Channels videos through WeChat Search: caption, author, time, length and cover, by latest or hottest, time posted and length, page by page |
| [WeChat Channels profile](https://feedmcp.com/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat_channels.users.get` | $0.03 | A Channels account: name, bio, avatar, region, verification and video count |
| [WeChat Channels account videos](https://feedmcp.com/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat_channels.users.videos.list` | $0.03 | An account's videos, newest first, with likes, saves, forwards and comments, page by page |
| [WeChat Channels video comments](https://feedmcp.com/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat_channels.videos.comments.list` | $0.03 | Comments under a video: text, time, commenter, region and likes, page by page |
| [WeChat Channels live replays](https://feedmcp.com/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat_channels.users.live_replays.list` | $0.09 | A Channels account’s live replays: title, start time, length, cover, likes, comments, shares and saves, page by page |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Search WeChat Channels for EV review videos and pull the comments from the top video

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/wechat_channels/videos/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.03"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.03 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### Is there an API or MCP server to read WeChat Channels videos, comments and live replays?

Yes. FeedMCP provides **7 public WeChat Channels endpoints**: video search, account profiles, account video lists, video details and comments (**$0.03/call**), comment replies (**$0.025/call**) and live replay lists (**$0.09/call**), accessible over both REST API and MCP.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.03 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [No API Key Needed: Connect ChatGPT or Claude to Xiaohongshu & Douyin via OAuth MCP (2026)](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Can ChatGPT read Xiaohongshu (RedNote) notes and comments? (OAuth MCP, no API key)](https://feedmcp.com/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I let Claude or Cursor read Xiaohongshu notes, comments and PGY data?](https://feedmcp.com/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can an AI agent read Douyin videos, comments, trends and Xingtu data?](https://feedmcp.com/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I let ChatGPT, Claude or other AI read WeChat Official Account articles, read counts and comments?](https://feedmcp.com/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/can-ai-read-wechat-channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
