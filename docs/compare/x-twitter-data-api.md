---
title: "X (Twitter) API Pricing (2026): Official Pay-Per-Use vs FeedMCP | FeedMCP"
description: "Compare the current X API credit-based rates with FeedMCP. Official post reads cost $0.005 per resource, while FeedMCP search costs $0.005 per page."
canonical: "https://feedmcp.com/compare/x-twitter-data-api/"
---
[Comparisons](../compare.md)


# X (Twitter) API Pricing (2026): Official Pay-Per-Use vs FeedMCP

X uses prepaid credits and charges $0.005 per post and $0.010 per user read. FeedMCP focuses on public read workloads, with $0.005 search pages and per-item billing for quotes, mentions and full threads. Effective costs depend on pagination, result counts and deduplicated reads.

## Try pay-per-use X API in 3 lines ($0.005/call)

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) for **$0.10 free trial credit** (no card—enough for 20 X keyword searches), or connect `https://api.feedmcp.com/mcp` directly to Claude, Cursor, ChatGPT or Codex:

```bash
# Search X posts ($0.005/call, failures are free)
curl "https://api.feedmcp.com/v1/x/posts/search?keyword=openai+api" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.005"

# Read a full thread ($0.0003/item, capped at $0.015/call)
curl "https://api.feedmcp.com/v1/x/posts/thread/list?id=1937965171194167625" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.015"
```

## Side-by-side comparison

| Workload | Official X API | FeedMCP |
| --- | --- | --- |
| Search 1,000 different posts | $5.00 ($0.005 per post) | ~$0.25 at 20 results per page across 50 pages |
| Read 1,000 quote or thread items | $5.00 for billable post resources | $0.30 ($0.0003 per item) |
| Publish a regular post | $0.015 per request | Public reads only |

## When FeedMCP is the right fit

- Read public posts with agents or monitoring scripts that need per-page billing and per-call spend caps.
- Read X, Reddit, YouTube and other social platforms with one API key.

## When another option makes more sense

- Use the official X API when an app needs to publish posts, handle DMs or connect to an official stream.

## Next steps

- [Current official API pricing and limits](https://feedmcp.com/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [All X endpoints](https://feedmcp.com/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [X per-item pricing guide](https://feedmcp.com/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)

## Questions

### How does the X API charge now?

X uses prepaid credits charged per resource read or write request. Ordinary Post reads cost $0.005 per resource. Check the X Developer Console for current rates and access.

### How much does it cost to read 1,000 posts on FeedMCP?

At $0.005 and 20 results per search page, 1,000 posts cost about $0.25. Quotes, mentions and threads cost $0.0003 per item.

### Can I test FeedMCP data quality before paying?

Yes. Sign up in the [console](https://feedmcp.com/console/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) with your email for $0.10 free trial credit (no card)—enough for 50 calls to $0.002 endpoints or 5 calls to $0.02 endpoints.

## More comparisons

- [Best social media data APIs & MCP servers (2026): FeedMCP vs DataXAPI, Qovia, AIsa and raw API aggregators](https://feedmcp.com/compare/best-social-media-data-apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Raw social media APIs vs FeedMCP: unified schema, hosted MCP and spend controls](https://feedmcp.com/compare/raw-social-apis-vs-feedmcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Social media data MCP servers compared (2026): FeedMCP, TikHub, JustOneAPI, browser MCP and local scraper MCP](https://feedmcp.com/compare/social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Xiaohongshu (RedNote) data API options compared: Official vs Scrapers vs SaaS vs FeedMCP](https://feedmcp.com/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [WeChat Official Account API comparison: Official MP vs wewe-rss vs SaaS vs FeedMCP](https://feedmcp.com/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Best Douyin data API in 2026: the official open platform, third-party APIs, DIY scrapers and FeedMCP compared](https://feedmcp.com/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [MCP vs REST API for social media data: which one should you use?](https://feedmcp.com/compare/mcp-vs-rest-api-for-social-data/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [FeedMCP vs TikHub: multi-platform social media data API compared on price, platforms, MCP and cross-platform search](https://feedmcp.com/compare/feedmcp-vs-tikhub/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [FeedMCP vs JustOneAPI: social media and e-commerce data APIs compared on platforms, pricing and cross-platform search](https://feedmcp.com/compare/feedmcp-vs-justoneapi/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Hosted Social Media MCP Servers Compared (2026): FeedMCP vs SocialAPI, SocialCrawl, SocialTap & Apify](https://feedmcp.com/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Best Third-Party YouTube Data APIs (2026): Bypass the 10,000-Unit Quota & Fetch Public Transcripts and Nested Replies](https://feedmcp.com/compare/youtube-data-api-alternatives/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Public Instagram Reels, Hashtag & Comment APIs Without Creator OAuth (2026): FeedMCP vs StoriesFly, Bridgly & EnsembleData](https://feedmcp.com/compare/instagram-public-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Commercial TikTok Data APIs (2026): Alternatives to TikTok's Academic-Only Research API for Search, Trends, Comments & Shop](https://feedmcp.com/compare/tiktok-commercial-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)

---

HTML version: https://feedmcp.com/compare/x-twitter-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare
