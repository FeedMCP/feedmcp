---
title: "Telegram API: 3 endpoints, pay per call | FeedMCP"
description: "Telegram data API: posts and accounts, from $0.002 a call."
canonical: "https://feedmcp.com/apis/telegram/"
---
[Data APIs](../apis.md) / Telegram


# Telegram data API

Call 3 public Telegram endpoints over one unified REST API and hosted MCP server — covering posts and accounts from **$0.002/call**, pay per call with no subscription and **$0.00 charged on failures**. No Telegram account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 3 endpoints

### Posts (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Telegram channel messages](https://feedmcp.com/apis/telegram/channels/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A public channel's messages, newest first, with views and reactions, page by page | $0.002 |
| [Telegram message](https://feedmcp.com/apis/telegram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One message in a public channel: text, media, views and reactions | $0.002 |

### Accounts (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Telegram channel](https://feedmcp.com/apis/telegram/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A public channel: title, description, photo, verification, subscribers and media counts | $0.002 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Telegram MCP server guide](https://feedmcp.com/mcp/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Put the numbers for this Telegram post in a table."
- "How did this Telegram account's last 10 posts do?"
- "What did this Telegram account post this week? Pick the 3 most viewed."

## Questions

### How much does the Telegram API cost?

From $0.002 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Telegram account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

Public channels only: a channel is the name after t.me/, a message is the number after t.me/channel/.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Telegram?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Official API Pricing：Is the Telegram API Free? (2026) Bot API, MTProto (api_id) & Gateway Pricing](https://feedmcp.com/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can I monitor public Telegram channels via REST API without MTProto?](https://feedmcp.com/answers/telegram-public-channel-monitoring-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/telegram/](https://feedmcp.com/apis/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
