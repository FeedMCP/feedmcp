# FeedMCP for DeepSeek Harness (`@feedmcp/dsh`)

[中文](README.md) | English

Query live public social media, creator marketing, ad library, and e-commerce data across **21 global and Chinese platforms (193 endpoints)** directly inside **DeepSeek Harness (dsh)**: TikTok (+ Ads Library & TikTok Shop), YouTube, Instagram, X (Twitter), Threads, Telegram, Reddit, LinkedIn (+ Ads), Facebook, Pinterest, Meta Ad Library, Google Ads Transparency, Xiaohongshu (RedNote + PGY), Douyin (+ Xingtu & Ocean Engine index), Kuaishou, WeChat Official Accounts/Channels/Search, Weibo, Zhihu, and Bilibili.

**Nothing to self-host, no platform logins or cookies, pay per call from $0.0003 (failed, timed-out, and 404 calls are always free).**

## What this plugin does

1. Connects FeedMCP's hosted remote MCP server (`https://api.feedmcp.com/mcp`) via DSH's official `@deepseek-ai/dsh-mcp-client`, exposing 4 compact tools: `mcp__feedmcp__find`, `describe`, `call`, and `account`.
2. Bundles the `feedmcp-data` skill: discover endpoints and quote prices for free first, enforce per-call `max_price` and `idempotency_key` guardrails, and guide key setup cleanly when `FEEDMCP_API_KEY` is missing.

## Install

```sh
dsh plugin --profile desktop add @feedmcp/dsh
```

Replace `desktop` with your active profile name (`web`, `tui`, etc.).

## API Key

`find` and `describe` work with **no key and no charge**. To fetch data with `call`:

1. Sign up at **[FeedMCP Console](https://feedmcp.com/console/keys/?utm_source=dsh_plugin)** for **$0.10 free trial credit** (no card required, balances never expire).
2. Create a dedicated API key for DSH with a per-key spend cap.
3. Export `FEEDMCP_API_KEY` in the environment before starting DeepSeek Harness:

```sh
export FEEDMCP_API_KEY="<your-feedmcp-api-key>"
```

The key is read only from `process.env.FEEDMCP_API_KEY` and sent via the `Authorization: Bearer` header—never written to disk or placed in URLs.

## Verify

```sh
npm test
```

Validates the `dsh.bundle` manifest, `cordis.patch.yml`, `SKILL.md` frontmatter, and performs a live unauthenticated MCP check (`initialize`, `tools/list`, and free `find`) against `https://api.feedmcp.com/mcp`.

## Links

- Get a free API key ($0.10 credit): https://feedmcp.com/console/keys/?utm_source=dsh_plugin
- Endpoints & pricing: https://feedmcp.com/pricing/?utm_source=dsh_plugin
- `llms.txt`: https://feedmcp.com/llms.txt
- Issues & support: https://github.com/FeedMCP/feedmcp/issues or support@feedmcp.com

MIT License.
