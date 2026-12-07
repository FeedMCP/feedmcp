---
title: "X (Twitter) API Pricing (2026): Tiers & $0.002 Pay-Per-Use | FeedMCP"
description: "2026 X (Twitter) API pricing: Free, Basic ($200/mo), Pro ($5,000/mo) & Enterprise vs FeedMCP pay-per-use ($0.002/call, $0.30/1k items). $0.10 free trial."
canonical: "https://feedmcp.com/compare/x-twitter-data-api/"
---
[Comparisons](../compare.md)


# X (Twitter) API Pricing (2026): Tiers & $0.002 Pay-Per-Use

In 2026, official X (Twitter) API v2 tiers require fixed monthly commitments: **Free has practically no read search quota, Basic costs $200/month (15,000 post reads), Pro costs $5,000/month (1M reads), and Enterprise starts at $42,000+/month**. For read-only workloads—tweet search, threads, X Articles, transcripts, quotes, mentions and AI agents—**FeedMCP charges $0/month with pay-per-use pricing ($0.002/call, ~$0.10 per 1,000 search results; $0.0003/item = $0.30 per 1,000 quotes/mentions/threads; failures free)**, cutting typical spend by over 95%.

## Official X (Twitter) API v2 pricing tiers (2026) vs FeedMCP

| Plan / Provider | Monthly fee | Monthly read cap | Effective cost / 1,000 tweets | Write / Post access | Best for |
| --- | --- | --- | --- | --- | --- |
| X Official Free | $0 / month | ~100 post reads (no search) | Not viable for reads | Write-only (~500 posts/mo) | Simple posting bots |
| X Official Basic | **$200 / month** | 15,000 post reads | ~$13.33 at full cap (higher if unused) | Yes | Small apps that must post tweets |
| X Official Pro | **$5,000 / month** | 1,000,000 post reads | ~$5.00 at full cap | Yes + Filtered Streams | Commercial SaaS & streaming apps |
| X Official Enterprise | **$42,000+ / month** | Custom contract | Custom enterprise quote | Full write + firehose | Large media & enterprise analytics |
| **FeedMCP Pay-Per-Use** | **$0 / month** (never expires) | No monthly ceiling | **~$0.10** (search pages) / **$0.30** (per-item quotes/mentions) | Read-only public data | AI agents (MCP), monitoring, indie apps & research |

## Side-by-side comparison

| Monthly workload | Official X API cost | Estimated FeedMCP cost | Unit math |
| --- | --- | --- | --- |
| AI assistant reading 10 tweets or X Articles/day | $200 / month (Basic) | ~**$0.60 / month** | 300 calls × $0.002 ($0 monthly floor) |
| Fetch 1,000 tweets via keyword search (~50 pages) | $200 / month minimum | ~**$0.10 total** | 50 calls × $0.002 (`x.posts.search`) |
| 20 keyword searches + 10 full threads per day | $200 / month (Basic) | ~**$2.10 / month** | Threads billed per item at $0.0003 |
| 10,000 quotes or @mentions monitored per month | $200 / month (near cap) | ~**$3.00 / month** | 10,000 × $0.0003 ($0.30 per 1,000 items) |
| 50,000 tweets & replies read per month | $5,000 / month (exceeds Basic) | ~**$5.00 / month** | ~2,500 calls × $0.002 |
| Posting tweets, DMs or real-time Filtered Streams | $200 – $5,000 / month | Not supported (read-only public data) | Official X API required for writes/streams |

## Try pay-per-use X API in 3 lines ($0.002/call)

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) for **$0.10 free trial credit** (no card—enough for 50 X calls), or connect `https://api.feedmcp.com/mcp` directly to Claude, Cursor, ChatGPT or Codex:

```bash
# Search X posts ($0.002/call, failures are free)
curl "https://api.feedmcp.com/v1/x/posts/search?query=openai+api&limit=20" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.002"

# Read a full thread ($0.0003/item, capped at $0.015/call)
curl "https://api.feedmcp.com/v1/x/posts/thread/list?id=1937965171194167625" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.015"
```

## When FeedMCP is the right fit

- Read-only workflows: tweet search, full threads, X Articles, video transcripts ($0.006), quotes/mentions ($0.0003/item) and trends
- Avoiding the $200/month Basic floor while unlocking 20 other social & ad platforms (Reddit, YouTube, TikTok, Xiaohongshu) on one balance

## When another option makes more sense

- Your app posts tweets, sends DMs or requires real-time Filtered Streams → use the official X API

## Next steps

- [All 21 X (Twitter) endpoints](https://feedmcp.com/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [X per-item pricing guide](https://feedmcp.com/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Full pricing table](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Get $0.10 free trial key](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)

## Questions

### How much does the X (Twitter) API cost per month in 2026?

Official X API v2 plans are Free ($0, write-focused with virtually no read search), Basic ($200/month for 15,000 post reads), Pro ($5,000/month for 1M reads) and Enterprise ($42,000+/month). For read-only public data, FeedMCP has $0 monthly fees and starts at $0.002/call ($0.0003/item).

### Is there a pay-per-use Twitter / X API alternative without the $200/month Basic plan?

Yes. FeedMCP offers 21 read-only X endpoints with zero subscription: search, post details, replies and X Articles cost $0.002/call, while quotes, mentions and full threads cost $0.0003 per item returned—with failed calls completely free.

### How much does it cost to fetch 1,000 tweets, quotes or mentions?

On FeedMCP, fetching 1,000 tweets via paginated search (~50 calls to `x.posts.search`) costs ~$0.10, and fetching 1,000 quotes, mentions or thread items costs exactly $0.30 ($0.0003/item). Under X's official Basic tier ($200/mo for 15k reads), 1,000 tweets effectively costs at least $13.33 even at 100% utilization.

### Can I use the free X API tier for tweet search or AI agents?

No—X's Free tier does not include general search and caps monthly reads too low for AI research. With FeedMCP, you get $0.10 free trial credit (no card) and can connect Claude, Cursor, ChatGPT or Codex directly to https://api.feedmcp.com/mcp.

### Can I test FeedMCP data quality before paying?

Yes. Sign up in the [console](https://feedmcp.com/console/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare) with your email for $0.10 free trial credit (no card)—enough for 50 calls to $0.002 endpoints or 5 calls to $0.02 endpoints.

## More comparisons

- [Best social media data APIs & MCP servers (2026): FeedMCP vs DataXAPI vs Qovia vs AIsa vs TikHub](https://feedmcp.com/compare/best-social-media-data-apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [TikHub vs FeedMCP: Raw scraper endpoints vs unified AI schema & hosted MCP server](https://feedmcp.com/compare/tikhub-vs-feedmcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Social media MCP servers compared: FeedMCP vs browser MCP vs local scraper MCP](https://feedmcp.com/compare/social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Xiaohongshu (RedNote) data API options compared: Official vs Scrapers vs SaaS vs FeedMCP](https://feedmcp.com/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [WeChat Official Account API comparison: Official MP vs wewe-rss vs SaaS vs FeedMCP](https://feedmcp.com/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [Douyin & TikTok data API comparison: Official Research API vs Scrapers vs FeedMCP](https://feedmcp.com/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)
- [MCP vs REST API for social media data: which one should you use?](https://feedmcp.com/compare/mcp-vs-rest-api-for-social-data/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare)

---

HTML version: https://feedmcp.com/compare/x-twitter-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-compare
