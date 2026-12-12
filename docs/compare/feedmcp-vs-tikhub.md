---
title: "FeedMCP vs TikHub: multi-platform social media data API compared on price, platforms, MCP and cross-platform search | FeedMCP"
description: "Compare FeedMCP and TikHub on platform coverage, billing, free credit, failed-call billing, MCP setup and cross-platform keyword search. FeedMCP searches 16 platforms in one request and does not charge failed calls."
canonical: "https://feedmcp.com/compare/feedmcp-vs-tikhub/"
---
[Comparisons](../compare.md)


# FeedMCP vs TikHub: multi-platform social media data API compared on price, platforms, MCP and cross-platform search

**TikHub** lists 1,000+ endpoints across 16 platforms on its site (often several Web and App variants per platform) and charges per request. **FeedMCP** offers one curated endpoint per action (193 across 21 platforms), returns the same fields on every platform and does not charge failed calls. It can also **search 16 platforms by keyword in one request**, which fits "type a brand, see every platform" monitoring and AI agents that use one MCP address. Pick FeedMCP for merged cross-platform results, one schema and spend controls.

## Type a brand, search 8 Chinese platforms at once

This one request searches Weibo, Xiaohongshu, Douyin, Kuaishou, Bilibili, Zhihu, WeChat Official Accounts and WeChat Channels, merged by publish time. At current prices it costs $0.0865; the 8 global platforms cost $0.0195 and all 16 cost $0.106. Platforms that answer with no results are still charged; platforms that fail or time out are free.

```bash
# Luckin Coffee: weibo, xiaohongshu, douyin, kuaishou, bilibili, zhihu, wechat_mp, wechat_channels
curl -G "https://api.feedmcp.com/v1/search/posts" \
  --data-urlencode "keyword=Luckin Coffee" -d platforms=cn \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.0865"
```

## Side-by-side comparison

| Criteria | FeedMCP | TikHub |
| --- | --- | --- |
| Platforms & endpoints | 21 platforms, 193 endpoints, one endpoint per action | 16 platforms, 1,000+ endpoints, often several series per platform (Web, App V3…) |
| Platforms only one side has | Telegram, Facebook, Pinterest, Meta Ad Library, Google Ads Transparency, WeChat Search and WeChat Index | Xigua, Lemon8, plus datasets and a Douyin / TikTok live-room WebSocket |
| Response fields | Every platform maps to the same Post, Comment and Account objects | Common `code / message / data` envelope; fields inside `data` vary by platform and API series |
| Cross-platform keyword search | ✅ `search.posts` searches up to 16 platforms in one request and merges the results | No merged cross-platform search listed on its site; call each platform separately |
| Billing | Per call, every endpoint's price published; one request across 8 Chinese platforms costs $0.0865 | Per request (unit prices on its pricing page) |
| Failed calls | Failed calls are free; cross-platform search charges only platforms that answered | Pricing page says each request is billed independently; failed-request billing is not stated |
| Spend controls | Per-call `X-Max-Price`, 24-hour `Idempotency-Key`, per-key spend caps | 10 RPS per endpoint by default; higher RPS sold monthly |
| MCP | One address, `api.feedmcp.com/mcp`, for every platform, with 4 tools (`find`, `describe`, `call`, `account`) | One MCP address per platform (`mcp.tikhub.io/{platform}/mcp`), 990+ tools in total |
| Free trial | $0.10 on sign-up, no card | $0.05 on sign-up (about 50 requests); some endpoints do not accept it |
| Payment | Alipay, card, Apple Pay, Google Pay; $10 minimum top-up | PayPal, Alipay ($250 daily limit), USDT |

## Sources

TikHub details come from its pricing page (tikhub.io/pricing) and tikhub.io/llms-full.txt, checked on 2026-12-08. Prices and endpoints change, so confirm on TikHub's site; if anything here is out of date, write to us and we will correct it.

## When FeedMCP is the right fit

- Brand monitoring or social listening where one request should return merged results from many platforms
- AI agents (Claude, Cursor and others) that should reach every platform through one MCP address, with per-call and per-key spend limits
- You need Telegram, Pinterest, the Meta or Google ad libraries, or WeChat Index

## Next steps

- [Cross-platform search & social listening](https://feedmcp.com/social-listening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [FeedMCP vs JustOneAPI](https://feedmcp.com/compare/feedmcp-vs-justoneapi/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Full price list](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)

## Questions

### What does it cost to query several platforms on FeedMCP?

Price the job: one request across 8 Chinese platforms costs $0.0865, 8 global platforms $0.0195 and all 16 $0.106; failed platforms are free and results arrive merged. Having an agent review a Douyin creator's latest 30 videos and comments costs about $0.066. Every endpoint's price is on FeedMCP's pricing page; TikHub lists its unit prices on its own pricing page.

### Can TikHub search several platforms in one request?

As of 2026-12-08, TikHub's site lists no merged cross-platform search; you call each platform's search separately. FeedMCP's `search.posts` searches up to 16 platforms per request.

### Do both support MCP?

TikHub has one MCP address per platform, so you add one server per platform. FeedMCP uses one address for every platform; the agent finds endpoints and prices with the free `find` and `describe` tools, then calls.

### Can I test FeedMCP data quality before paying?

Yes. Sign up in the [console](https://feedmcp.com/console/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) with your email for $0.10 free trial credit (no card)—enough for 50 calls to $0.002 endpoints or 5 calls to $0.02 endpoints.

## More comparisons

- [Best social media data APIs & MCP servers (2026): FeedMCP vs DataXAPI, Qovia, AIsa and raw API aggregators](https://feedmcp.com/compare/best-social-media-data-apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Raw social media APIs vs FeedMCP: unified schema, hosted MCP and spend controls](https://feedmcp.com/compare/raw-social-apis-vs-feedmcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Social media data MCP servers compared (2026): FeedMCP, TikHub, JustOneAPI, browser MCP and local scraper MCP](https://feedmcp.com/compare/social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Xiaohongshu (RedNote) data API options compared: Official vs Scrapers vs SaaS vs FeedMCP](https://feedmcp.com/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [WeChat Official Account API comparison: Official MP vs wewe-rss vs SaaS vs FeedMCP](https://feedmcp.com/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Best Douyin data API in 2026: the official open platform, third-party APIs, DIY scrapers and FeedMCP compared](https://feedmcp.com/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [X (Twitter) API Pricing (2026): Official Pay-Per-Use vs FeedMCP](https://feedmcp.com/compare/x-twitter-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [MCP vs REST API for social media data: which one should you use?](https://feedmcp.com/compare/mcp-vs-rest-api-for-social-data/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [FeedMCP vs JustOneAPI: social media and e-commerce data APIs compared on platforms, pricing and cross-platform search](https://feedmcp.com/compare/feedmcp-vs-justoneapi/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Hosted Social Media MCP Servers Compared (2026): FeedMCP vs SocialAPI, SocialCrawl, SocialTap & Apify](https://feedmcp.com/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Best Third-Party YouTube Data APIs (2026): Bypass the 10,000-Unit Quota & Fetch Public Transcripts and Nested Replies](https://feedmcp.com/compare/youtube-data-api-alternatives/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Public Instagram Reels, Hashtag & Comment APIs Without Creator OAuth (2026): FeedMCP vs StoriesFly, Bridgly & EnsembleData](https://feedmcp.com/compare/instagram-public-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Commercial TikTok Data APIs (2026): Alternatives to TikTok's Academic-Only Research API for Search, Trends, Comments & Shop](https://feedmcp.com/compare/tiktok-commercial-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)

---

HTML version: https://feedmcp.com/compare/feedmcp-vs-tikhub/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare

---

> Live page: [https://feedmcp.com/compare/feedmcp-vs-tikhub/](https://feedmcp.com/compare/feedmcp-vs-tikhub/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
