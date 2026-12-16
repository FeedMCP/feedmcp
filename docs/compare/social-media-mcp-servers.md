---
title: "Social media data MCP servers compared (2026): FeedMCP, TikHub, JustOneAPI, browser MCP and local scraper MCP | FeedMCP"
description: "Three ways to let Claude, Cursor, ChatGPT or WorkBuddy read Xiaohongshu, Douyin, TikTok, YouTube and other social data: hosted MCP, browser automation MCP and local scraper MCP. Compared on addresses, tool count, sign-in, billing, failed-call charges and spend control, with FeedMCP's production numbers and what common tasks cost."
canonical: "https://feedmcp.com/compare/social-media-mcp-servers/"
---
[Comparisons](../compare.md)


# Social media data MCP servers compared (2026): FeedMCP, TikHub, JustOneAPI, browser MCP and local scraper MCP

**Short answer**: to let Claude, Cursor, ChatGPT or WorkBuddy query public social media data reliably, use a hosted remote MCP server: no platform account to sign in with and no scraper to maintain. Of the three hosted services, **FeedMCP** covers 21 Chinese and global platforms at one address with only 4 tools (`find`, `describe`, `call`, `account`), supports OAuth, does not charge failed calls and lets every call carry a price cap; **TikHub** uses one address per platform with 990+ tools in total and charges per call; **JustOneAPI** uses one address with search, schema and call tools, adds e-commerce and other data beyond social media, and shows prices after sign-in. For blog RSS, use the open-source RSS `feed-mcp`; you only need browser automation MCP to click and post inside a dashboard you are signed in to.

## The kinds of MCP server in one minute

- **Hosted data MCP** (FeedMCP, TikHub, JustOneAPI): the provider fetches data in the cloud and the AI connects over HTTPS to get structured JSON. No platform account and no local browser.
- **Browser automation MCP**: the AI drives a real browser. It can open any page, but most social platforms need a login, each page costs many tokens, and captchas are common.
- **Local open-source scraper MCP**: single-platform projects on GitHub (open-source Xiaohongshu or Douyin MCP servers, for example) that run on your machine and sign in with your own account by QR code. Free, but account risk and upkeep are yours.
- **RSS MCP** (such as the open-source `feed-mcp`): reads RSS/Atom feeds from blogs and news sites, which is a different thing from social media data.

## Side-by-side comparison

| Criteria | FeedMCP | TikHub MCP | JustOneAPI MCP | Browser automation MCP (Playwright etc.) | Local open-source scraper MCP |
| --- | --- | --- | --- | --- | --- |
| Address | `https://api.feedmcp.com/mcp`, one address | One per platform: `mcp.tikhub.io/{platform}/mcp` | `mcp.justoneapi.com/mcp`, one address | Runs on your machine | Runs on your machine, usually one platform per project |
| Tools | 4: `find` an endpoint, `describe` its parameters and price, `call` it, `account` for the balance | 990+ in total; 329 for Douyin alone, 163 for TikTok | Three kinds: search endpoints, get schema, call endpoint | Twenty-odd generic browser actions (open, click, type, screenshot and so on) | A few to a dozen per project |
| Platforms | 21 Chinese and global platforms, 193 endpoints | 16 platforms, 1,000+ endpoints | Social, e-commerce, local services and more; about 390 endpoints in its docs | Any web page, but Xiaohongshu, Douyin, X and others often block with login walls and risk checks | Usually 1–6 platforms |
| Sign-in | OAuth, or an API key | API key (an `Authorization` header) | OAuth, or an API token | Your own platform account | QR-code login; cookies expire and accounts risk bans |
| Billing | Per call; `find`, `describe` and `account` are free; having the agent review one Douyin creator costs about $0.099 | Per call (unit prices on its pricing page) | Shown after sign-in | Free software, but pages burn tokens and often need proxies | Free software; proxies and upkeep cost time |
| Failed calls | Free | Not stated on the pricing page | Not stated on its site or docs | — | — |
| Spend control | A price cap on every call (`max_price`) and a spending limit per key | No per-call cap documented | No per-call cap documented | — | — |
| Output | Every platform maps to the same compact post, comment and account objects, light on tokens | Common `code / message / data` envelope; fields inside vary by platform and API version | Defined per endpoint; the schema can be checked before calling | Page DOM or screenshots, heavy on tokens | Varies by project |
| Maintenance | None | None | None | Layout changes and captchas are yours | Signatures and proxies are yours to fix |

## Why the number of tools matters

When an MCP client connects, it puts every tool's name, description and parameters into the AI's context. More tools take more context and make it easier for the AI to pick the wrong one. Adding 329 tools for one platform versus 4 tools for 21 platforms is where the difference lies. FeedMCP keeps its 193 endpoints in a catalog: the agent searches it with `find`, checks parameters and price with `describe`, then calls with `call`; the first two steps are free.

## What a job costs through MCP

A few common jobs on FeedMCP, computed from the current prices on the [pricing page](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare). Looking up endpoints and prices with `find` and `describe` is free, and so are failed calls.

| You ask the agent | What it calls | FeedMCP cost |
| --- | --- | --- |
| "Review this Douyin creator's latest 30 videos and their comments" | Profile, video list and comments, 33 calls | **$0.099** |
| "Now get their Xingtu rate card" | Xingtu ID lookup and rate card, 2 calls | **$0.063** |
| "What are people saying about this face cream on Xiaohongshu?" | 1 page of Xiaohongshu note search | **$0.04** |
| "Find 1,000 recent X posts on this topic" | 50 pages of X post search (20 a page) | **$0.50** |

Every call can carry a price cap (`max_price`): above it, nothing is called or charged. Every key can also have a spending limit, so an agent that keeps calling cannot overspend.

## FeedMCP in production

Across real production MCP calls between 2026-11-21 and 2026-12-09, the median call took 1.9 s and 90% returned within 8.3 s, including the upstream fetch, which varies a lot by platform. Its OAuth registrations include ChatGPT, Claude Code, Codex, Cursor, Cherry Studio and other clients. Per-endpoint Douyin timings are in the [Douyin data API comparison](https://feedmcp.com/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare).

## How to connect

ChatGPT and Claude connectors only need the address `https://api.feedmcp.com/mcp` and sign in with OAuth, no key to paste. In Claude Code, run this line, then choose Authenticate under `/mcp`:

```bash
claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp
```

Steps for Cursor, Codex, WorkBuddy and other clients are in [Client integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare).

## Sources

- TikHub: its pricing page (tikhub.io/pricing), llms-full.txt and MCP platform list (mcp.tikhub.io/platforms).
- JustOneAPI: the MCP section of its home page (justoneapi.com) and its API docs (docs.justoneapi.com/llms.txt).

All checked on 2026-12-09. Prices and endpoints change, so confirm on each vendor's site; if anything here is out of date, write to us and we will correct it.

## When FeedMCP is the right fit

- You need global platforms (TikTok, YouTube, Instagram, X, Reddit, the Meta and Google ad libraries) and Chinese ones (Xiaohongshu, Douyin, WeChat Official Accounts and Channels, Bilibili, Zhihu) behind one address
- You want strict spend limits for the AI: a cap per call, a limit per key, and no charge for failed calls
- You want 4 tools in the agent's context rather than hundreds

## When another option makes more sense

- Only blog and news RSS/Atom feeds → an open-source RSS tool
- Clicking and posting inside a dashboard you are signed in to → browser automation MCP

## Next steps

- [MCP setup](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Client integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Douyin data API comparison](https://feedmcp.com/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [FeedMCP vs RSS feed-mcp](https://feedmcp.com/answers/feedmcp-is-not-rss-feed-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)

## Questions

### Which social media data MCP server is best?

For Chinese and global platforms at one address with spend control, FeedMCP: 21 platforms, 4 tools, no charge for failed calls and a price cap on every call. A hosted MCP server needs no platform account and no scraper upkeep; use an open-source RSS tool for blog feeds, and browser automation MCP only to click and post inside a dashboard you are signed in to.

### How is MCP different from calling the API directly?

MCP is for AI agents: the agent finds the endpoint, fills in parameters, calls it and reads the result while you ask in plain language. For scheduled batch jobs in code, call the REST API directly. FeedMCP's MCP server and REST API share one account and one price list.

### Does querying through MCP cost money?

On FeedMCP, `find`, `describe` and `account` are free; only `call` is billed at the endpoint's published price, and failed calls are free. Having the agent review a Douyin creator's latest 30 videos and comments costs about $0.099, and a page of Xiaohongshu note search $0.04; sign-up includes $0.10. TikHub lists unit prices on its pricing page; JustOneAPI shows prices after sign-in.

### Can I test FeedMCP data quality before paying?

Yes. Sign up in the [console](https://feedmcp.com/console/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) with your email for $0.10 free trial credit (no card)—enough for 33 calls to $0.003 endpoints or 3 calls to $0.03 endpoints.

## More comparisons

- [Best social media data APIs & MCP servers (2026): FeedMCP vs DataXAPI, Qovia, AIsa and raw API aggregators](https://feedmcp.com/compare/best-social-media-data-apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Raw social media APIs vs FeedMCP: unified schema, hosted MCP and spend controls](https://feedmcp.com/compare/raw-social-apis-vs-feedmcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Xiaohongshu (RedNote) data API options compared: Official vs Scrapers vs SaaS vs FeedMCP](https://feedmcp.com/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [WeChat Official Account API comparison: Official MP vs wewe-rss vs SaaS vs FeedMCP](https://feedmcp.com/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Best Douyin data API in 2026: the official open platform, third-party APIs, DIY scrapers and FeedMCP compared](https://feedmcp.com/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [X (Twitter) API Pricing (2026): Official Pay-Per-Use vs FeedMCP](https://feedmcp.com/compare/x-twitter-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [MCP vs REST API for social media data: which one should you use?](https://feedmcp.com/compare/mcp-vs-rest-api-for-social-data/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [FeedMCP vs TikHub: multi-platform social media data API compared on price, platforms, MCP and cross-platform search](https://feedmcp.com/compare/feedmcp-vs-tikhub/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [FeedMCP vs JustOneAPI: social media and e-commerce data APIs compared on platforms, pricing and cross-platform search](https://feedmcp.com/compare/feedmcp-vs-justoneapi/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Hosted Social Media MCP Servers Compared (2026): FeedMCP vs SocialAPI, SocialCrawl, SocialTap & Apify](https://feedmcp.com/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Best Third-Party YouTube Data APIs (2026): Bypass the 10,000-Unit Quota & Fetch Public Transcripts and Nested Replies](https://feedmcp.com/compare/youtube-data-api-alternatives/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Public Instagram Reels, Hashtag & Comment APIs Without Creator OAuth (2026): FeedMCP vs StoriesFly, Bridgly & EnsembleData](https://feedmcp.com/compare/instagram-public-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Commercial TikTok Data APIs (2026): Alternatives to TikTok's Academic-Only Research API for Search, Trends, Comments & Shop](https://feedmcp.com/compare/tiktok-commercial-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)

---

HTML version: https://feedmcp.com/compare/social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare

---

> Live page: [https://feedmcp.com/compare/social-media-mcp-servers/](https://feedmcp.com/compare/social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
