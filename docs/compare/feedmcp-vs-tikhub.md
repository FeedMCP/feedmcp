---
title: "FeedMCP vs TikHub: multi-platform social media data API compared on price, platforms, MCP and cross-platform search | FeedMCP"
description: "Compare FeedMCP and TikHub on platform coverage, per-request price, free credit, failed-call billing, MCP setup and cross-platform keyword search. TikHub starts at $0.001 per request; FeedMCP searches 16 platforms in one request."
canonical: "https://feedmcp.com/compare/feedmcp-vs-tikhub/"
---
[Comparisons](../compare.md)


# FeedMCP vs TikHub: multi-platform social media data API compared on price, platforms, MCP and cross-platform search

**TikHub** offers more endpoints (1,000+ across 16 platforms per its site, often several Web and App variants per platform), lower unit prices ($0.001–$0.01 per request with daily volume discounts), plus datasets and a live-room WebSocket. **FeedMCP** keeps one endpoint per action (193 across 21 platforms), returns the same fields on every platform and does not charge failed calls. It can also **search 16 platforms by keyword in one request**, which fits "type a brand, see every platform" monitoring and AI agents that use one MCP address. Pick TikHub for the lowest unit price on a few platforms; pick FeedMCP for merged cross-platform results, one schema and spend controls.

## Type a brand, search 8 Chinese platforms at once

This one request searches Weibo, Xiaohongshu, Douyin, Kuaishou, Bilibili, Zhihu, WeChat Official Accounts and WeChat Channels, merged by publish time. At current prices it costs $0.0865; the 8 global platforms cost $0.0395 and all 16 cost $0.126. Platforms that answer with no results are still charged; platforms that fail or time out are free.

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
| Unit price | $0.002–$0.10 per call; Xiaohongshu note search $0.04 | $0.001–$0.01 per request with daily volume tiers down to $0.0005 (on some endpoints) |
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

## When another option makes more sense

- High volume on a few platforms where unit price matters most → TikHub's volume tiers are cheaper
- Xigua, Lemon8, live-room chat streams or bulk historical datasets → TikHub
- Several endpoint variants per platform to fail over between → TikHub offers multiple series

## Next steps

- [Cross-platform search & social listening](https://feedmcp.com/social-listening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [FeedMCP vs JustOneAPI](https://feedmcp.com/compare/feedmcp-vs-justoneapi/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Full price list](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)

## Questions

### Which is cheaper, TikHub or FeedMCP?

Per request, TikHub is cheaper ($0.001–$0.01 with volume discounts) than FeedMCP ($0.002–$0.10). To cover several platforms, FeedMCP's cross-platform search covers 8 Chinese platforms for $0.0865 in one request, failed platforms are free, and results arrive merged.

### Can TikHub search several platforms in one request?

As of 2026-12-08, TikHub's site lists no merged cross-platform search; you call each platform's search separately. FeedMCP's `search.posts` searches up to 16 platforms per request.

### Do both support MCP?

TikHub has one MCP address per platform, so you add one server per platform. FeedMCP uses one address for every platform; the agent finds endpoints and prices with the free `find` and `describe` tools, then calls.

### Can I test FeedMCP data quality before paying?

Yes. Sign up in the [console](https://feedmcp.com/console/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) with your email for $0.10 free trial credit (no card)—enough for 50 calls to $0.002 endpoints or 5 calls to $0.02 endpoints.

## More comparisons

- [Best social media data APIs & MCP servers (2026): FeedMCP vs DataXAPI, Qovia, AIsa and raw API aggregators](https://feedmcp.com/compare/best-social-media-data-apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Raw social media APIs vs FeedMCP: unified schema, hosted MCP and spend controls](https://feedmcp.com/compare/raw-social-apis-vs-feedmcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Social media MCP servers compared: FeedMCP vs browser MCP vs local scraper MCP](https://feedmcp.com/compare/social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Xiaohongshu (RedNote) data API options compared: Official vs Scrapers vs SaaS vs FeedMCP](https://feedmcp.com/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [WeChat Official Account API comparison: Official MP vs wewe-rss vs SaaS vs FeedMCP](https://feedmcp.com/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Douyin & TikTok data API comparison: Official Research API vs Scrapers vs FeedMCP](https://feedmcp.com/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [X (Twitter) API Pricing (2026): Official Pay-Per-Use vs FeedMCP](https://feedmcp.com/compare/x-twitter-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [MCP vs REST API for social media data: which one should you use?](https://feedmcp.com/compare/mcp-vs-rest-api-for-social-data/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [FeedMCP vs JustOneAPI: social media and e-commerce data APIs compared on platforms, pricing and cross-platform search](https://feedmcp.com/compare/feedmcp-vs-justoneapi/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)

---

HTML version: https://feedmcp.com/compare/feedmcp-vs-tikhub/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare

---

> Live page: [https://feedmcp.com/compare/feedmcp-vs-tikhub/](https://feedmcp.com/compare/feedmcp-vs-tikhub/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
