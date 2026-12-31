---
title: "Best Douyin data API in 2026: the official open platform, third-party APIs, DIY scrapers and FeedMCP compared | FeedMCP"
description: "How to get Douyin videos, comments, accounts, search and Xingtu creator data: the official open platform, TikHub, JustOneAPI, analytics SaaS, DIY scrapers and FeedMCP compared on coverage, billing, failed-call charges and MCP, with FeedMCP's measured latency and what common tasks cost."
canonical: "https://feedmcp.com/compare/douyin-and-tiktok-data-api/"
---
[Comparisons](../compare.md)


# Best Douyin data API in 2026: the official open platform, third-party APIs, DIY scrapers and FeedMCP compared

**Short answer**: for Douyin videos, comments, accounts, search and creator data, a third-party pay-per-call API is the least work. Douyin's open platform is built around user authorization, so it mostly returns the authorizing account's own data, and video search needs a separate permission; a DIY scraper means maintaining `a_bogus` signatures, slider captchas and proxy pools forever. Among third parties, **TikHub** has about 330 Douyin endpoints (often several Web and App versions of one action) and charges per call; **JustOneAPI** documents 61 Douyin endpoints focused on Xingtu, live rooms and Douyin e-commerce, with prices shown only after sign-in; **FeedMCP** offers a curated set of 30 commonly used endpoints (12 Xingtu, 8 Ocean Engine Index), does not charge failed calls and lets every call carry a price cap; reviewing one creator (profile, latest 30 videos and the first page of comments on each) costs about $0.099, and watching 10 keywords for a month about $9.00. The same key and the same fields also cover TikTok, Xiaohongshu, YouTube and the rest of its 33 platforms, with one MCP address for AI agents.

## Pick by need (the one-minute version)

- Just videos, comments, accounts and search: any of the three third parties will do; the difference is in billing. FeedMCP does not charge failed calls and lets every call carry a price cap, so you know what a job costs before you run it.
- Filtering creators by Xingtu rate cards, follower insights and cost efficiency: FeedMCP has 12 commonly used Xingtu endpoints (creator search, profile, rate card, follower and audience insights, reach, cost efficiency, similar creators and more), and a Douyin account maps straight to a Xingtu ID for its rate card.
- Douyin alongside TikTok, Xiaohongshu, YouTube and Instagram: FeedMCP. All 33 platforms return the same post, comment and account fields, so you write one parser.
- Only your own brand account's data: use the Douyin open platform, the official and most authoritative source.
- Letting an AI query Douyin from Claude, Cursor or WorkBuddy: all three third parties offer a remote MCP server. TikHub uses one address per platform with 329 tools for Douyin alone; JustOneAPI and FeedMCP use one address each, and FeedMCP exposes only 4 tools, so the agent looks things up in the catalog before calling and spends less context.

## Side-by-side comparison

| Option | Douyin coverage | Billing | Failed calls and spend control | Free trial | AI / MCP |
| --- | --- | --- | --- | --- | --- |
| **FeedMCP** | 30 endpoints: 10 core (videos, comments and replies, accounts, search, trending, daily account data), 12 Xingtu, 8 Ocean Engine Index | Per call, every endpoint's price published; reviewing one creator (33 calls) costs about $0.099 | Failed calls free; a price cap on every call and a spending limit per key | $0.10 on sign-up, no card | One address for all 33 platforms, 4 tools; OAuth supported |
| **TikHub** | About 330 endpoints across Web, App V3, search, billboard, Xingtu, Ocean Engine Index, DOU+ and more, often several versions of one action | Per call (unit prices on its pricing page) | Failed-call billing not stated on the pricing page; no per-call cap documented | $0.05 on sign-up (about 50 calls); some endpoints excluded | One address per platform, 329 Douyin tools; API key |
| **JustOneAPI** | 61 in its docs, covering core data, Xingtu, live rooms, e-commerce and Douyin Index | Prices shown after sign-in | Failed-call billing not stated on its site or docs | Free online trial after sign-up | One address; OAuth or API token |
| Douyin open platform (official) | Built around user authorization: the authorizing account's profile, follower insights and video data; video and image-post search need separate permissions; no endpoint for comments on arbitrary videos or Xingtu rate cards | Developer registration, an app and review | — | — | None |
| Analytics SaaS (Chanmama, Feigua and others) | Dashboards, rankings and creator databases; raw data APIs usually need a membership or an enterprise deal | Membership or annual enterprise fee | — | Varies | Varies |
| DIY scraper | Anything visible on the web, in theory | Proxies, accounts and engineering time | Failures and account bans are your cost | — | Build it yourself |

## What a job costs

Unit prices alone do not tell you the bill; pricing the job does. The table is computed from the current prices in the [Douyin endpoint catalog](https://feedmcp.com/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare), and failed calls are not charged.

| Task | Calls made | Calls | FeedMCP cost |
| --- | --- | --- | --- |
| Review one creator | 1 profile call + 2 pages of videos (the latest 30) + the first page of comments on each of the 30 videos | 33 | **$0.099** |
| Review one creator with their Xingtu rate card | All of the above + 1 call to map the account to a Xingtu ID + 1 rate card call | 35 | **$0.162** |
| Read 200 comments on one viral video | 10 pages of comments at 20 a page | 10 | **$0.03** |
| Compare Xingtu rate cards for 30 candidate creators | 1 Xingtu ID lookup + 1 rate card call per creator | 60 | **$1.89** |
| Watch 10 keywords for a month | One page of the newest videos per keyword per day, 10 × 30 days | 300 | **$9.00** |

The $0.10 sign-up credit needs no card, covers the first row in full, and is enough for 33 comment pages or 3 video searches. Every call can carry a price cap (above it, nothing is called or charged), and every key can have a spending limit, so a looping script or agent cannot overspend. This request searches this week's most-liked camping videos with the call capped at $0.03:

```bash
curl -G "https://api.feedmcp.com/v1/douyin/videos/search" \
  --data-urlencode "keyword=露营" -d sort=likes -d time=week \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.03"
```

## FeedMCP's Douyin endpoints, measured

This table shows the latency of real FeedMCP production calls between 2026-11-21 and 2026-12-09, counting only requests with a valid key and valid parameters. Time runs from FeedMCP receiving the request to returning the result, including the upstream fetch.

| Endpoint | Median time | 90% returned within |
| --- | --- | --- |
| [Douyin video search](https://feedmcp.com/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) | 2.8 s | 3.3 s |
| [Douyin video comments](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) | 1.5 s | 2.4 s |
| [Douyin account](https://feedmcp.com/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) | 4.9 s | 6.4 s |
| [Douyin account videos](https://feedmcp.com/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) | 2.9 s | 8.4 s |
| [Douyin video](https://feedmcp.com/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) | 1.4 s | 2.5 s |
| [Douyin account search](https://feedmcp.com/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) | 2.1 s | 2.5 s |

Failed calls are not charged; current prices are in the [Douyin endpoint catalog](https://feedmcp.com/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare).

## Compliance: what to take and what to leave

- **Public content only**: public videos, public comments, public profiles, rankings and indexes. Private videos, friends-only content and direct messages are off limits through any channel. FeedMCP neither needs nor accepts your Douyin account or cookies.
- **Go easy on personal data**: commenters' nicknames and avatars are personal information. For sentiment work, take what you need and report aggregates; do not build profiles of individuals or use them for unsolicited marketing. Processing personal information in China falls under the Personal Information Protection Law.
- **Do not mirror the platform**: republishing scraped videos and captions in bulk, or building a product that competes directly with Douyin, invites unfair-competition and copyright disputes.
- **Ask counsel before commercial use**: this page is not legal advice; the limits depend on your use, volume and jurisdiction. FeedMCP's rules are in its [acceptable use policy](https://feedmcp.com/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare).

## What about TikTok

TikTok's official Research API is open only to approved academic researchers, and its Commercial Content API covers ads and other commercial content, so neither fits product or business analysis. FeedMCP has 15 TikTok endpoints: videos, comments and replies, accounts, search and trending searches, plus the TikTok ad library, TikTok Shop products and reviews, and video transcripts ($0.006 a call). They share the key and the fields with the Douyin endpoints, so a cross-border team can watch Douyin and TikTok side by side.

## Sources

- TikHub: its pricing page (tikhub.io/pricing), OpenAPI document (api.tikhub.io/openapi.json) and MCP platform list (mcp.tikhub.io/platforms).
- JustOneAPI: its home page (justoneapi.com) and API docs (docs.justoneapi.com/llms.txt).
- Douyin open platform: the OpenAPI list and the "Douyin video search" reference in its developer docs (developer.open-douyin.com).

All checked on 2026-12-09. Prices and endpoints change, so confirm on each vendor's site; if anything here is out of date, write to us and we will correct it.

## When FeedMCP is the right fit

- Cross-border brands and sellers watching Douyin trends in China next to TikTok and TikTok Shop abroad, or adding Xiaohongshu and YouTube, all with one set of fields
- Letting Claude, Cursor, WorkBuddy and other AI agents query Douyin through one MCP address with 4 tools and OAuth, no key pasted into the client
- Strict spend control: failed calls are free, every call can carry a price cap, and every key can have a spending limit

## When another option makes more sense

- Only your own brand account, or an app built on user authorization → the Douyin open platform
- Marketers who want rankings and creator lookups in a web dashboard without code → analytics SaaS such as Chanmama or Feigua

## Next steps

- [All 30 Douyin endpoints and prices](https://feedmcp.com/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [All 15 TikTok endpoints](https://feedmcp.com/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Call the Douyin API from Python](https://feedmcp.com/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [FeedMCP vs TikHub](https://feedmcp.com/compare/feedmcp-vs-tikhub/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [FeedMCP vs JustOneAPI](https://feedmcp.com/compare/feedmcp-vs-justoneapi/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)

## Questions

### Does Douyin have an official API, and can it search other people's videos?

Douyin has an open platform, but most of its endpoints are built on user authorization and return the authorizing account's own profile, follower and video data. There is an official "Douyin video search" endpoint (scope `aweme.dy.video_search`), which needs a separate permission that the platform reviews. Its OpenAPI list has no endpoint for comments on arbitrary videos or for Xingtu rate cards (checked 2026-12-09).

### How much does a Douyin data API cost?

Third parties mostly charge per call, so it is easier to price the job. On FeedMCP, reviewing one creator's latest 30 videos plus the first page of comments on each costs about $0.099, adding their Xingtu rate card about $0.162, and watching 10 keywords for a month about $9.00; failed calls are free and every endpoint's price is published in the catalog. TikHub lists unit prices on its pricing page; JustOneAPI shows prices after sign-in.

### Am I charged for failed calls?

Not on FeedMCP: requests that fail upstream or time out are not charged. As of 2026-12-09, TikHub's and JustOneAPI's public pages do not say whether failed requests are billed.

### Is it legal to get Douyin data through an API?

Analyzing public content is usually fine, but stay away from private content, handle personal data such as commenters' nicknames sparingly, and do not mirror the platform or build a directly competing product. Check with counsel before commercial use; this page is not legal advice.

### Can I use it in Claude, Cursor or WorkBuddy?

Yes. Add `https://api.feedmcp.com/mcp` as a remote MCP server, authorize with OAuth or an API key, and ask things like "find this week's most-liked camping videos and summarize what commenters complain about". The agent finds endpoints and prices with the free `find` and `describe` tools before calling.

### Can I test FeedMCP data quality before paying?

Yes. Sign up in the [console](https://feedmcp.com/console/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) with your email for $0.10 free trial credit (no card)—enough for 33 calls to $0.003 endpoints or 3 calls to $0.03 endpoints.

## More comparisons

- [Best social media data APIs & MCP servers (2026): FeedMCP vs DataXAPI, Qovia, AIsa and raw API aggregators](https://feedmcp.com/compare/best-social-media-data-apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Raw social media APIs vs FeedMCP: unified schema, hosted MCP and spend controls](https://feedmcp.com/compare/raw-social-apis-vs-feedmcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Social media data MCP servers compared (2026): FeedMCP, TikHub, JustOneAPI, browser MCP and local scraper MCP](https://feedmcp.com/compare/social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Xiaohongshu (RedNote) data API options compared: Official vs Scrapers vs SaaS vs FeedMCP](https://feedmcp.com/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [WeChat Official Account API comparison: Official MP vs wewe-rss vs SaaS vs FeedMCP](https://feedmcp.com/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [X (Twitter) API Pricing (2026): Official Pay-Per-Use vs FeedMCP](https://feedmcp.com/compare/x-twitter-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [MCP vs REST API for social media data: which one should you use?](https://feedmcp.com/compare/mcp-vs-rest-api-for-social-data/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [FeedMCP vs TikHub: multi-platform social media data API compared on price, platforms, MCP and cross-platform search](https://feedmcp.com/compare/feedmcp-vs-tikhub/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [FeedMCP vs JustOneAPI: social media and e-commerce data APIs compared on platforms, pricing and cross-platform search](https://feedmcp.com/compare/feedmcp-vs-justoneapi/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Hosted Social Media MCP Servers Compared (2026): FeedMCP vs SocialAPI, SocialCrawl, SocialTap & Apify](https://feedmcp.com/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Best Third-Party YouTube Data APIs (2026): Bypass the 10,000-Unit Quota & Fetch Public Transcripts and Nested Replies](https://feedmcp.com/compare/youtube-data-api-alternatives/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Public Instagram Reels, Hashtag & Comment APIs Without Creator OAuth (2026): FeedMCP vs StoriesFly, Bridgly & EnsembleData](https://feedmcp.com/compare/instagram-public-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Commercial TikTok Data APIs (2026): Alternatives to TikTok's Academic-Only Research API for Search, Trends, Comments & Shop](https://feedmcp.com/compare/tiktok-commercial-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)

---

HTML version: https://feedmcp.com/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare

---

> Live page: [https://feedmcp.com/compare/douyin-and-tiktok-data-api/](https://feedmcp.com/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
