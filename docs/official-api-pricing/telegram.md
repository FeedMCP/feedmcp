---
title: "Is the Telegram API Free? (2026) Bot API, MTProto (api_id) & Gateway Pricing | FeedMCP"
description: "Telegram's Bot API and MTProto API are $0 (only Gateway codes at $0.01 and paid broadcasts cost money), but reading external public channel history requires a phone-bound user account. Compare with FeedMCP at $0.002/call."
canonical: "https://feedmcp.com/official-api-pricing/telegram/"
---
[Official API Pricing](../official-api-pricing.md) / Telegram


# Is the Telegram API Free? (2026) Bot API, MTProto (api_id) & Gateway Pricing

**Yes, $0: Telegram's Bot API and MTProto API (`api_id`) are free to use**, and Telegram only charges for **Gateway verification codes ($0.01 per delivered code)** and **paid bot broadcasts beyond 30 messages/second (0.1 Stars per message)**. However, monitoring external public channels with official APIs has a catch: bots only receive messages in channels they are members of, while reading channel history via MTProto (`messages.getHistory`) requires a **phone-verified user account** and carries account-ban risk for automated scraping. With **FeedMCP**, you read public Telegram channel info, message history and individual posts at **$0.002/call** with no bot, no `api_id` and no phone number—$0.10 free trial credit (up to 50 calls) and failed calls free.

Verified 2026-12-09 · Live FeedMCP prices synced from [prices.json](https://feedmcp.com/prices.json)

## What does the official Telegram API cost? Quotas & access rules

Telegram offers three developer APIs—two are free ($0) and the third is a metered SMS-alternative verification gateway:

| Official API | What it is for | Price | Requirements & limits |
| --- | --- | --- | --- |
| Bot API | Chatbots, replying to users and posting to chats the bot belongs to | **$0 (Free)**; paid broadcasts above 30 msg/s cost **0.1 Stars/msg** | Created via `@BotFather`; free limits ~1 msg/s per chat, 20/min per group, ~30/s overall; paid broadcasts require 100k Stars balance & 100k MAU |
| MTProto API (Telegram API) | Building full Telegram clients or user-level automation | **$0 (Free)** | Requires a Telegram phone number to obtain `api_id` and `api_hash` at `my.telegram.org` (one per phone number) |
| Gateway API | Delivering login verification codes to phone numbers | **$0.01 / delivered code** (free to your own number) | Verification delivery only; does not read channels |

## When the official API is enough

- You are building an interactive bot, alert notifier or managing channels/groups where your bot is an admin (Bot API is free and reliable).
- You want cheaper verification code delivery than international SMS (Gateway at $0.01/delivered code).

## Where the official API runs out or blocks you

- **Bots cannot pull history from channels they are not in:** Bots only receive updates from chats they belong to, and MTProto's `messages.getHistory` explicitly rejects bot tokens—user sessions only.
- **Phone-bound user accounts risk permanent bans:** Telegram monitors logins via unofficial clients and permanently bans accounts flagged for automated polling or flooding.
- **Stateful MTProto sessions clash with AI agents & serverless:** Maintaining Telethon/GramJS session files and persistent TCP sockets is fragile in serverless jobs and MCP agents.

## What the same jobs cost with FeedMCP

FeedMCP provides 3 stateless public Telegram channel endpoints via REST and MCP—pass a channel handle or message link, pay per call, failed calls free:

| Job | Endpoint | Price | Estimated cost | Failure & empty rule |
| --- | --- | --- | --- | --- |
| List a public channel's messages (text, views, media) | [`telegram.channels.posts.list`](https://feedmcp.com/apis/telegram/channels/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.002** | ~50 pages ≈ $0.10 per 1,000 messages | Failures, timeouts & 404 free |
| Fetch one public channel message by URL/ID | [`telegram.posts.get`](https://feedmcp.com/apis/telegram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.002** | 1,000 messages = $2.00 | Failures, timeouts & 404 free |
| Channel name, description & subscriber count | [`telegram.channels.get`](https://feedmcp.com/apis/telegram/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.002** | 1,000 channels = $2.00 | Failures, timeouts & 404 free |

## Call it in 3 lines or from your AI (MCP)

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) for **$0.10 free trial credit** (no card), or connect the hosted MCP server `https://api.feedmcp.com/mcp` directly to ChatGPT, Claude, Cursor or Codex (OAuth 2.1 supported). Every call supports `X-Max-Price`, 24-hour `Idempotency-Key` deduplication and per-key spend caps.

### cURL

```bash
curl "https://api.feedmcp.com/v1/telegram/channels/posts/list?id=durov&limit=20" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.002"
```

### Ask your AI over MCP

> Fetch the last 20 posts from public Telegram channel @durov, rank by views and summarize the key updates

## Why teams pick FeedMCP

- **Zero charge on failures, timeouts or 404s**: unlike providers that still bill when an upstream platform fails or times out, FeedMCP marks every response with `charged` and bills only on success.
- **No monthly floor & non-expiring credit**: pay per call with $0.10 free trial credit (no card, no enterprise contract).
- **One normalized JSON schema across 21 platforms**: cut LLM token overhead and reuse one parser across global & Chinese platforms.
- **Built-in spend guardrails**: per-key spend caps, `X-Max-Price` per-call ceilings and 24-hour `Idempotency-Key` replay.

## Frequently asked questions

### Is the Telegram API free in 2026?

Yes. Both the Bot API and MTProto API are $0. Telegram only charges $0.01 per delivered Gateway verification code and 0.1 Stars/message for optional paid bot broadcasts above 30 messages/second.

### How can I monitor public Telegram channels without a phone number or Telethon?

Call FeedMCP's `telegram.channels.posts.list` ($0.002/call) with the channel handle—no phone number, no `api_id` and no MTProto session to maintain.

### Can FeedMCP read private Telegram groups or DMs?

No. FeedMCP strictly reads public Telegram channels only.

### Am I charged if a Telegram channel does not exist or becomes private?

No. Missing or inaccessible channels return `not_found` with `charged: false`.

## Official sources

Official Telegram pricing and quota details verified on 2026-12-09 from:

- [Telegram: Bots FAQ (rate limits & paid broadcasts)](https://core.telegram.org/bots/faq)
- [Telegram: Obtaining your api_id (free of charge)](https://core.telegram.org/api/obtaining_api_id)
- [Telegram Gateway pricing ($0.01/code)](https://core.telegram.org/gateway)
- [Telegram MTProto: messages.getHistory (users only)](https://core.telegram.org/method/messages.getHistory)

## More about Telegram

- [All 3 Telegram API endpoints](https://feedmcp.com/apis/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Telegram MCP server setup](https://feedmcp.com/mcp/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Monitor public Telegram channels without MTProto](https://feedmcp.com/answers/telegram-public-channel-monitoring-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

## Other official API pricing guides

- [YouTube Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [TikTok Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Instagram Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [X (Twitter) Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Reddit Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [WeChat Official Accounts Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Xiaohongshu (RedNote) Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

---

HTML version: https://feedmcp.com/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing
