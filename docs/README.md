# FeedMCP Full Documentation Mirror (21 Platforms · 193 Endpoints)

> Mirrored daily from [feedmcp.com](https://feedmcp.com/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index) (English & Simplified Chinese are mirrored in this repo; all 14 localized versions are live on feedmcp.com). Looking for Chinese docs? See **[中文完整文档索引 (`docs/zh/README.md`)](./zh/README.md)**.
>
> **Official site in 14 languages**: [English](https://feedmcp.com/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index) · [简体中文](https://feedmcp.com/zh/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index) · [繁體中文](https://feedmcp.com/zh-hant/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index) · [日本語](https://feedmcp.com/ja/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index) · [한국어](https://feedmcp.com/ko/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index) · [Español](https://feedmcp.com/es/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index) · [Português](https://feedmcp.com/pt/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index) · [Français](https://feedmcp.com/fr/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index) · [Deutsch](https://feedmcp.com/de/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index) · [Русский](https://feedmcp.com/ru/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index) · [Bahasa Indonesia](https://feedmcp.com/id/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index) · [Tiếng Việt](https://feedmcp.com/vi/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index) · [Türkçe](https://feedmcp.com/tr/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index) · [Italiano](https://feedmcp.com/it/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index)
>
> **Remote MCP endpoint**: `https://api.feedmcp.com/mcp` (Streamable HTTP — `find` and `describe` are free with no key)
> **Free trial**: Sign up at [FeedMCP Console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-index) for **$0.10 free credit** (no card) · [Pricing](./pricing.md) · [MCP Setup](./mcp-setup.md) · [Spend Guardrails](./guardrails.md)

## Machine-Readable Specs & Entry Points

- [Agent setup instructions (`agents.md`)](./agents.md) · [Auth guide (`auth.md`)](./auth.md)
- [`llms.txt`](./llms.txt) · [`llms-full.txt`](./llms-full.txt) · [Chinese `zh/llms.txt`](./zh/llms.txt)
- [`openapi.json`](./openapi.json) · [`prices.json`](./prices.json)

## 1. Platform MCP Guides (21 Platforms)

- [Bilibili MCP Server: 8 Endpoints for AI Agents](./mcp/bilibili.md)
- [Douyin MCP Server: 29 Endpoints for AI Agents](./mcp/douyin.md)
- [Facebook MCP Server: 4 Endpoints for AI Agents](./mcp/facebook.md)
- [Google Ads Transparency MCP Server: 3 Endpoints for AI Agents](./mcp/google.md)
- [Instagram MCP Server (Hosted OAuth 2.1, No Login): 9 Public Data Endpoints for Claude, ChatGPT & Cursor](./mcp/instagram.md)
- [Kuaishou MCP Server: 8 Endpoints for AI Agents](./mcp/kuaishou.md)
- [LinkedIn MCP Server (Hosted OAuth 2.1, No Login): 8 Public Data Endpoints for Claude, ChatGPT & Cursor](./mcp/linkedin.md)
- [Meta Ad Library MCP Server: 5 Endpoints for AI Agents](./mcp/meta.md)
- [Pinterest MCP Server: 3 Endpoints for AI Agents](./mcp/pinterest.md)
- [Reddit MCP Server (Hosted OAuth 2.1, No Login): 6 Public Data Endpoints for Claude, ChatGPT & Cursor](./mcp/reddit.md)
- [Telegram MCP Server: 3 Endpoints for AI Agents](./mcp/telegram.md)
- [Threads MCP Server: 5 Endpoints for AI Agents](./mcp/threads.md)
- [TikTok MCP Server (Hosted OAuth 2.1, No Login): 15 Public Data Endpoints for Claude, ChatGPT & Cursor](./mcp/tiktok.md)
- [WeChat Search MCP Server: 3 Endpoints for AI Agents](./mcp/wechat.md)
- [WeChat Channels MCP Server: 7 Endpoints for AI Agents](./mcp/wechat_channels.md)
- [WeChat Official Accounts MCP Server: 8 Endpoints for AI Agents](./mcp/wechat_mp.md)
- [Weibo MCP Server: 8 Endpoints for AI Agents](./mcp/weibo.md)
- [X (Twitter) MCP Server (Hosted OAuth 2.1, No Login): 21 Public Data Endpoints for Claude, ChatGPT & Cursor](./mcp/x.md)
- [Xiaohongshu (RedNote) MCP Server: 22 Endpoints for AI Agents](./mcp/xiaohongshu.md)
- [YouTube MCP Server (Hosted OAuth 2.1, No Login): 8 Public Data Endpoints for Claude, ChatGPT & Cursor](./mcp/youtube.md)
- [Zhihu MCP Server: 10 Endpoints for AI Agents](./mcp/zhihu.md)

## 2. AI Client Integrations (12 Clients)

- [Connect ChatGPT to Live Reddit, X, YouTube, TikTok, Instagram & LinkedIn via OAuth MCP](./integrations/chatgpt.md)
- [Connect FeedMCP to Cherry Studio (Social Media Data MCP & API)](./integrations/cherry-studio.md)
- [Connect Claude Code to YouTube, X, Instagram, TikTok, LinkedIn & Reddit via Remote MCP](./integrations/claude-code.md)
- [Connect Claude Desktop & Claude.ai to Reddit, X, YouTube, TikTok, IG & LinkedIn MCP (OAuth 2.1)](./integrations/claude.md)
- [Connect OpenAI Codex CLI to YouTube, X, Instagram, TikTok, LinkedIn & Reddit MCP](./integrations/codex.md)
- [Connect Cursor to YouTube, X, Instagram, TikTok, LinkedIn & Reddit via Remote MCP](./integrations/cursor.md)
- [Connect FeedMCP to DeepSeek (Social Media Data MCP & API)](./integrations/deepseek.md)
- [Connect FeedMCP to Dify & n8n Workflows (Social Media Data MCP & API)](./integrations/dify-n8n.md)
- [Connect FeedMCP to Doubao Work (Social Media Data MCP & API)](./integrations/doubao.md)
- [Connect FeedMCP to Qwen (Tongyi / Model Studio) (Social Media Data MCP & API)](./integrations/qwen.md)
- [Connect FeedMCP to Windsurf (Social Media Data MCP & API)](./integrations/windsurf.md)
- [Connect FeedMCP to WorkBuddy (Social Media Data MCP & API)](./integrations/workbuddy.md)

## 3. Core API Documentation & Data Objects

- [Authentication | FeedMCP docs](./docs/authentication.md)
- [Billing | FeedMCP docs](./docs/billing.md)
- [Errors | FeedMCP docs](./docs/errors.md)
- [MCP Tools Reference: 4 Compact Tools for YouTube, X, Instagram, TikTok, LinkedIn & Reddit (No Context Bloat) | FeedMCP docs](./docs/mcp.md)
- [Objects | FeedMCP docs](./docs/objects.md)
- [Quickstart | FeedMCP docs](./docs/quickstart.md)
- [Requests and responses | FeedMCP docs](./docs/requests.md)

## 4. Browse by Capability Role

- [Cross-Platform Ad Library API (Meta, Google, TikTok & LinkedIn)（12 endpoints，$0.004 and up）](./roles/ads.md)
- [Cross-Platform Social Media Comments & Replies API（27 endpoints，$0.002 and up）](./roles/comments.md)
- [Creator Marketing & Influencer Rate Card API (Douyin Xingtu & Xiaohongshu PGY)（27 endpoints，$0.002 and up）](./roles/creators.md)
- [Social Commerce Product & Buyer Review API (TikTok Shop & Xiaohongshu Shop)（4 endpoints，$0.004 and up）](./roles/ecommerce.md)
- [Multi-Platform Social Media Search & Brand Mention API（36 endpoints，$0.0004 and up）](./roles/search.md)
- [Video Transcript & Subtitle Extraction API（7 endpoints，$0.006 and up）](./roles/transcripts.md)
- [Real-Time Trending Topics & Search Index API（19 endpoints，$0.002 and up）](./roles/trends.md)

## 5. Guides & Comparisons

### Guides
- [Production guardrails for AI agents: spend caps, X-Max-Price & idempotency](./guides/ai-agent-cost-control.md)
- [Does Bilibili Have an API? Python Guide for Video Search, Coins, Favorites & Comments (2026)](./guides/bilibili-api-python.md)
- [Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](./guides/brand-share-of-voice-wechat-index-api.md)
- [Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script](./guides/competitor-ad-library-monitor.md)
- [Does Douyin Have an API? Python Guide to Search Videos, Views & Comments (2026)](./guides/douyin-api-python.md)
- [Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)](./guides/douyin-xiaohongshu-keyword-heat-ecommerce.md)
- [Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](./guides/social-comment-pain-point-mining.md)
- [Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](./guides/tiktok-youtube-transcripts-ai.md)
- [WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays](./guides/wechat-channels-api-python.md)
- [Python guide: fetch WeChat Official Account articles, stats and comments](./guides/wechat-mp-articles-python.md)
- [Does Weibo Have an API? Python Guide for Real-Time Search, Comments & Hot Search (2026)](./guides/weibo-api-python.md)
- [Low-cost X (Twitter) monitoring with per-item pricing ($0.0003/item)](./guides/x-twitter-pay-per-item-guide.md)
- [Xiaohongshu (RedNote) API in Python (2026): No Cookies](./guides/xiaohongshu-api-python.md)
- [Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)](./guides/xingtu-pgy-creator-screening-api.md)
- [Does Zhihu Have an API? Python Guide to Search Q&As, Read Full Answers & Comments (2026)](./guides/zhihu-api-python.md)

### Comparisons
- [Best social media data APIs & MCP servers (2026): FeedMCP vs DataXAPI, Qovia, AIsa and raw API aggregators](./compare/best-social-media-data-apis.md)
- [Best Douyin data API in 2026: the official open platform, third-party APIs, DIY scrapers and FeedMCP compared](./compare/douyin-and-tiktok-data-api.md)
- [FeedMCP vs JustOneAPI: social media and e-commerce data APIs compared on platforms, pricing and cross-platform search](./compare/feedmcp-vs-justoneapi.md)
- [FeedMCP vs TikHub: multi-platform social media data API compared on price, platforms, MCP and cross-platform search](./compare/feedmcp-vs-tikhub.md)
- [Public Instagram Reels, Hashtag & Comment APIs Without Creator OAuth (2026): FeedMCP vs StoriesFly, Bridgly & EnsembleData](./compare/instagram-public-data-api.md)
- [MCP vs REST API for social media data: which one should you use?](./compare/mcp-vs-rest-api-for-social-data.md)
- [Raw social media APIs vs FeedMCP: unified schema, hosted MCP and spend controls](./compare/raw-social-apis-vs-feedmcp.md)
- [Social media data MCP servers compared (2026): FeedMCP, TikHub, JustOneAPI, browser MCP and local scraper MCP](./compare/social-media-mcp-servers.md)
- [Commercial TikTok Data APIs (2026): Alternatives to TikTok's Academic-Only Research API for Search, Trends, Comments & Shop](./compare/tiktok-commercial-data-api.md)
- [WeChat Official Account API comparison: Official MP vs wewe-rss vs SaaS vs FeedMCP](./compare/wechat-mp-data-api.md)
- [Hosted Social Media MCP Servers Compared (2026): FeedMCP vs SocialAPI, SocialCrawl, SocialTap & Apify](./compare/western-social-media-mcp-servers.md)
- [X (Twitter) API Pricing (2026): Official Pay-Per-Use vs FeedMCP](./compare/x-twitter-data-api.md)
- [Xiaohongshu (RedNote) data API options compared: Official vs Scrapers vs SaaS vs FeedMCP](./compare/xiaohongshu-data-api.md)
- [Best Third-Party YouTube Data APIs (2026): Bypass the 10,000-Unit Quota & Fetch Public Transcripts and Nested Replies](./compare/youtube-data-api-alternatives.md)

## 6. Free Hot Search Tools

- [Douyin (Chinese TikTok) Comment Exporter (Free): CSV, Excel & Replies](./tools/douyin-comment-export.md)
- [Hot Search Today & Daily Archives](./tools/hot-search.md)
- [2026-12-12 Bilibili Hot Search](./tools/hot-search/bilibili.md)
- [2026-12-12 Douyin Hot Search](./tools/hot-search/douyin.md)
- [2026-12-12 Kuaishou Trending](./tools/hot-search/kuaishou.md)
- [2026-12-12 Weibo Hot Search](./tools/hot-search/weibo.md)
- [2026-12-12 X (Twitter) Trends](./tools/hot-search/x.md)
- [2026-12-12 Zhihu Hot List](./tools/hot-search/zhihu.md)
- [WeChat Official Account Article Exporter (Markdown) & Read Count Lookup](./tools/wechat-article-export.md)
- [WeChat Index Online Lookup: 30-Day Daily Trend & CSV / Excel Export](./tools/wechat-index.md)
- [Xiaohongshu (RedNote) Comment Exporter (Free): Export CSV, Excel & Replies](./tools/xiaohongshu-comment-export.md)

## 7. Answers & Troubleshooting

- [How do I fix Bilibili API error -412 or -352 anti-bot blocks?](./answers/bilibili-error-412-and-352.md)
- [How can AI read Bilibili videos, comments, creator uploads and trending charts?](./answers/can-ai-read-bilibili.md)
- [How can an AI agent read Douyin videos, comments, trends and Xingtu data?](./answers/can-ai-read-douyin.md)
- [How can AI read Instagram posts, Reels and comments without logging in?](./answers/can-ai-read-instagram.md)
- [How can AI read Reddit subreddit posts, comments and transcripts for market research?](./answers/can-ai-read-reddit.md)
- [Is there an API or MCP server to read WeChat Channels videos, comments and live replays?](./answers/can-ai-read-wechat-channels.md)
- [How do I let ChatGPT, Claude or other AI read WeChat Official Account articles, read counts and comments?](./answers/can-ai-read-wechat-official-accounts.md)
- [How can AI read X (Twitter) posts, full threads, X Articles and trends?](./answers/can-ai-read-x-twitter.md)
- [How can AI fetch YouTube video transcripts, comments and channel videos?](./answers/can-ai-read-youtube-transcripts.md)
- [How can AI read Zhihu Q&As, Zhihu Hot List and Weibo trending posts & comments?](./answers/can-ai-read-zhihu-and-weibo.md)
- [Can ChatGPT read Xiaohongshu (RedNote) notes and comments? (OAuth MCP, no API key)](./answers/can-chatgpt-read-xiaohongshu.md)
- [How can Claude or Cursor read TikTok videos, transcripts, comments, ads and TikTok Shop?](./answers/can-claude-read-tiktok.md)
- [How do I let Claude or Cursor read Xiaohongshu notes, comments and PGY data?](./answers/can-claude-read-xiaohongshu.md)
- [Do Chanmama, Qiangua or Newrank have public APIs? What can developers & AI use instead?](./answers/chanmama-qiangua-newrank-api-alternative.md)
- [How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?](./answers/chatgpt-claude-oauth-mcp-reddit-x-youtube.md)
- [No API Key Needed: Connect ChatGPT or Claude to Xiaohongshu & Douyin via OAuth MCP (2026)](./answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin.md)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](./answers/connect-openclaw-antigravity-grok-to-social-media-mcp.md)
- [What are Douyin a_bogus, msToken and sec_uid, and how do I avoid signing them?](./answers/douyin-a-bogus-mstoken-sec-uid.md)
- [How do I export Bilibili video comments and nested replies?](./answers/export-bilibili-comments.md)
- [How can I export Douyin video comments cheaply for feedback analysis?](./answers/export-douyin-comments-csv.md)
- [How can I export posts and comments from a public Instagram account?](./answers/export-instagram-posts-and-comments.md)
- [How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API?](./answers/export-meta-and-tiktok-ad-library.md)
- [How do I export TikTok video comments to CSV for product research?](./answers/export-tiktok-comments-csv.md)
- [How do I export TikTok Shop product listings and buyer reviews via API?](./answers/export-tiktok-shop-products-and-reviews.md)
- [How do I export a WeChat Official Account's article history and full text?](./answers/export-wechat-mp-article-history.md)
- [How do I export a full X (Twitter) thread, quotes and replies?](./answers/export-x-twitter-threads-and-replies.md)
- [How do I batch export Xiaohongshu comments and replies to CSV or Excel?](./answers/export-xiaohongshu-comments-csv.md)
- [How do I batch export transcripts and comments for a YouTube channel?](./answers/export-youtube-comments-and-transcripts.md)
- [How do I export top answers and comments for a Zhihu question?](./answers/export-zhihu-answers-and-comments.md)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](./answers/extract-video-transcripts-subtitles-api-mcp.md)
- [Is FeedMCP the same as open-source RSS feed-mcp tools?](./answers/feedmcp-is-not-rss-feed-mcp.md)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](./answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa.md)
- [How do I find low-follower viral notes and winning topics on Xiaohongshu with AI?](./answers/find-low-follower-viral-notes-xiaohongshu.md)
- [Is there an API to get WeChat Official Account article reads, likes and shares?](./answers/get-wechat-article-reads-likes-api.md)
- [How much does a social media data API cost? Is there a pay-per-call option?](./answers/how-much-does-social-media-api-cost.md)
- [Instagram requires login and Graph API is restricted—how do I fetch public posts & Reels?](./answers/instagram-login-required-api.md)
- [Is using a public social media data API compliant and what are the boundaries?](./answers/is-public-social-media-data-api-legal.md)
- [How can I fetch public LinkedIn posts, company pages and ads without logging in?](./answers/linkedin-public-data-api-without-login.md)
- [MediaCrawler keeps breaking or requiring login—what is a reliable API alternative?](./answers/mediacrawler-alternative.md)
- [How can I query Douyin Ocean Engine (Juliang Suanshu) keyword index & audience data via API?](./answers/ocean-engine-douyin-index-api.md)
- [Is there a unified API for Pinterest pins/boards and Threads public posts?](./answers/pinterest-and-threads-data-api.md)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](./answers/raw-social-apis-with-mcp.md)
- [Looking for a pay-per-call Reddit API or GummySearch alternative for pain-point research?](./answers/reddit-api-gummysearch-alternative.md)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](./answers/social-media-sentiment-analysis-ai.md)
- [How can I monitor public Telegram channels via REST API without MTProto?](./answers/telegram-public-channel-monitoring-api.md)
- [TikTok scraper blocked or returning empty responses—what pay-per-call API works?](./answers/tiktok-scraper-blocked-alternative.md)
- [How can I use an API for TikTok Shop product research, store tracking and review mining?](./answers/tiktok-shop-competitor-research-api.md)
- [How do I track competitor ads across Meta, Google, TikTok and LinkedIn with one API?](./answers/track-competitor-ads-meta-google-tiktok-linkedin.md)
- [Official X (Twitter) API is $200/month—what is a cheaper pay-per-call alternative?](./answers/twitter-x-api-100-month-alternative.md)
- [How do I handle WeChat Official Account error 200013 (rate limit)?](./answers/wechat-error-200013-rate-limit.md)
- [How do I query WeChat Index, WeChat Search suggestions and account owners via API?](./answers/wechat-index-and-search-api.md)
- [Weibo scraper cookies keep expiring—what is a stable API alternative?](./answers/weibo-cookie-expired-alternative.md)
- [wewe-rss / we-mp-rss keeps breaking—what is a stable WeChat Official Account API alternative?](./answers/wewe-rss-alternative.md)
- [What is Douyin Xingtu data, and is there an API for creator rates and audience profiles?](./answers/what-is-douyin-xingtu-api.md)
- [What is Xiaohongshu PGY (Pugongying) data, and is there an API for creator metrics?](./answers/what-is-xiaohongshu-pgy-api.md)
- [Is there an API to read full X (Twitter) Articles programmatically?](./answers/x-article-and-thread-reader-api.md)
- [How do I fix Xiaohongshu error 461 or missing xsec_token when fetching notes?](./answers/xiaohongshu-error-461-xsec-token.md)
- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](./answers/youtube-transcript-api-ip-blocked.md)

## 8. All 193 Endpoints across 21 Platforms

### Platform Hubs
- [Bilibili Data API (2026): Video Search, Views/Coins/Favorites & Comments](./apis/bilibili.md)
- [Douyin Data API (2026): Keyword Video Search, Comments, Views & Xingtu](./apis/douyin.md)
- [Facebook API: 4 endpoints, pay per call](./apis/facebook.md)
- [Google Ads Transparency API: 3 endpoints, pay per call](./apis/google.md)
- [Instagram Public Data API (2026): Search Reels, Hashtag Posts, Profiles, Comments & Transcripts](./apis/instagram.md)
- [Kuaishou API: 8 endpoints, pay per call](./apis/kuaishou.md)
- [LinkedIn Public Data & Ad Library API (2026): Profiles, Company Posts & Keyword Search (No Login)](./apis/linkedin.md)
- [Meta Ad Library API: 5 endpoints, pay per call](./apis/meta.md)
- [Pinterest API: 3 endpoints, pay per call](./apis/pinterest.md)
- [Reddit Data API (2026): Sitewide Keyword Search, Subreddit Hot/Rising Feeds, Comments & Video Transcripts](./apis/reddit.md)
- [Telegram API: 3 endpoints, pay per call](./apis/telegram.md)
- [Threads API: 5 endpoints, pay per call](./apis/threads.md)
- [Commercial TikTok Data API (2026): Search Videos by Region, Creators, Trends, Comments, Shop & EU Ads](./apis/tiktok.md)
- [WeChat Search API: 3 endpoints, pay per call](./apis/wechat.md)
- [WeChat Channels Data API (2026): Creator Videos, Comments & Live Replays](./apis/wechat_channels.md)
- [WeChat Official Accounts API (2026): Article Search, Full Text, Reads & Comments](./apis/wechat_mp.md)
- [Weibo Data API (2026): Real-Time Keyword Search, Comments & Hot Search](./apis/weibo.md)
- [X (Twitter) Data API (2026): Search, Full Threads, Quotes, Lists, Communities & X Articles From $0.0003](./apis/x.md)
- [Xiaohongshu (RedNote) Data API (2026): Search Notes, Comments, Likes & PGY](./apis/xiaohongshu.md)
- [YouTube Data API (2026): Search Videos, Channels, Nested Comment Replies & Public Transcripts ($0.002)](./apis/youtube.md)
- [Zhihu Data API (2026): Search Questions & Answers, Full Text, Comments & Hot List](./apis/zhihu.md)

### Bilibili Data API (2026): Video Search, Views/Coins/Favorites & Comments (8 endpoints)

- **[Platform overview](./apis/bilibili.md)** · **[MCP guide](./mcp/bilibili.md)**
- [Bilibili trending searches API: $0.002 a call](./apis/bilibili/trends/list.md)
- [Bilibili uploader profile API: $0.002 a call](./apis/bilibili/users/get.md)
- [Bilibili account search API: $0.002 a call](./apis/bilibili/users/search.md)
- [Bilibili uploader videos API: $0.002 a call](./apis/bilibili/users/videos/list.md)
- [Bilibili video comments API: $0.002 a call](./apis/bilibili/videos/comments/list.md)
- [Bilibili comment replies API: $0.002 a call](./apis/bilibili/videos/comments/replies/list.md)
- [Bilibili video API: $0.002 a call](./apis/bilibili/videos/get.md)
- [Bilibili video search API: $0.003 a call](./apis/bilibili/videos/search.md)

### Douyin Data API (2026): Keyword Video Search, Comments, Views & Xingtu (29 endpoints)

- **[Platform overview](./apis/douyin.md)** · **[MCP guide](./mcp/douyin.md)**
- [Douyin creator audience (Ocean Engine) API: $0.002 a call](./apis/douyin/index/creators/audience/get.md)
- [Douyin creator core figures API: $0.002 a call](./apis/douyin/index/creators/metrics.md)
- [Douyin creator top videos API: $0.002 a call](./apis/douyin/index/creators/videos/list.md)
- [Douyin keyword audience API: $0.002 a call](./apis/douyin/index/keywords/audience/get.md)
- [Douyin keyword index API: $0.006 a call](./apis/douyin/index/keywords/history.md)
- [Douyin related keywords API: $0.002 a call](./apis/douyin/index/keywords/related.md)
- [Douyin live topics API: $0.002 a call](./apis/douyin/index/trends/list.md)
- [Douyin high-index videos API: $0.002 a call](./apis/douyin/index/videos/search.md)
- [Douyin trending list API: $0.002 a call](./apis/douyin/trends/list.md)
- [Douyin account API: $0.002 a call](./apis/douyin/users/get.md)
- [Douyin account daily figures API: $0.002 a call](./apis/douyin/users/history.md)
- [Douyin account search API: $0.002 a call](./apis/douyin/users/search.md)
- [Douyin account videos API: $0.002 a call](./apis/douyin/users/videos/list.md)
- [Douyin video comments API: $0.002 a call](./apis/douyin/videos/comments/list.md)
- [Douyin comment replies API: $0.002 a call](./apis/douyin/videos/comments/replies/list.md)
- [Douyin video API: $0.002 a call](./apis/douyin/videos/get.md)
- [Douyin video search API: $0.02 a call](./apis/douyin/videos/search.md)
- [Xingtu creator viewer profile API: $0.004 a call](./apis/douyin/xingtu/creators/audience/get.md)
- [Xingtu creator content mix API: $0.004 a call](./apis/douyin/xingtu/creators/content_mix/get.md)
- [Xingtu creator cost estimate API: $0.006 a call](./apis/douyin/xingtu/creators/costs/get.md)
- [Xingtu creator follower profile API: $0.004 a call](./apis/douyin/xingtu/creators/followers/get.md)
- [Xingtu creator profile API: $0.004 a call](./apis/douyin/xingtu/creators/get.md)
- [Douyin account to Xingtu ID API: $0.002 a call](./apis/douyin/xingtu/creators/lookup.md)
- [Xingtu creator performance API: $0.004 a call](./apis/douyin/xingtu/creators/metrics.md)
- [Xingtu creator rates API: $0.04 a call](./apis/douyin/xingtu/creators/rates/get.md)
- [Xingtu creator search API: $0.004 a call](./apis/douyin/xingtu/creators/search.md)
- [Xingtu similar creators API: $0.002 a call](./apis/douyin/xingtu/creators/similar/list.md)
- [Xingtu creator videos API: $0.004 a call](./apis/douyin/xingtu/creators/videos/list.md)
- [Xingtu video report API: $0.004 a call](./apis/douyin/xingtu/videos/report/get.md)

### Facebook API: 4 endpoints, pay per call (4 endpoints)

- **[Platform overview](./apis/facebook.md)** · **[MCP guide](./mcp/facebook.md)**
- [Facebook page API: $0.004 a call](./apis/facebook/pages/get.md)
- [Facebook page posts API: $0.004 a call](./apis/facebook/pages/posts/list.md)
- [Facebook post comments API: $0.004 a call](./apis/facebook/posts/comments/list.md)
- [Facebook post API: $0.004 a call](./apis/facebook/posts/get.md)

### Google Ads Transparency API: 3 endpoints, pay per call (3 endpoints)

- **[Platform overview](./apis/google.md)** · **[MCP guide](./mcp/google.md)**
- [Google ad API: $0.004 a call](./apis/google/ads/get.md)
- [Google advertiser ads API: $0.004 a call](./apis/google/advertisers/ads/list.md)
- [Google advertiser search API: $0.004 a call](./apis/google/advertisers/search.md)

### Instagram Public Data API (2026): Search Reels, Hashtag Posts, Profiles, Comments & Transcripts (9 endpoints)

- **[Platform overview](./apis/instagram.md)** · **[MCP guide](./mcp/instagram.md)**
- [Instagram hashtag posts API: $0.003 a call](./apis/instagram/hashtags/posts/list.md)
- [Instagram post comments API: $0.003 a call](./apis/instagram/posts/comments/list.md)
- [Instagram comment replies API: $0.003 a call](./apis/instagram/posts/comments/replies/list.md)
- [Instagram post API: $0.003 a call](./apis/instagram/posts/get.md)
- [Instagram transcript API: $0.006 a call](./apis/instagram/posts/transcript/get.md)
- [Instagram reels search API: $0.003 a call](./apis/instagram/reels/search.md)
- [Instagram profile API: $0.002 a call](./apis/instagram/users/get.md)
- [Instagram account posts API: $0.003 a call](./apis/instagram/users/posts/list.md)
- [Instagram account search API: $0.004 a call](./apis/instagram/users/search.md)

### Kuaishou API: 8 endpoints, pay per call (8 endpoints)

- **[Platform overview](./apis/kuaishou.md)** · **[MCP guide](./mcp/kuaishou.md)**
- [Kuaishou trending API: $0.002 a call](./apis/kuaishou/trends/list.md)
- [Kuaishou profile API: $0.02 a call](./apis/kuaishou/users/get.md)
- [Kuaishou account search API: $0.02 a call](./apis/kuaishou/users/search.md)
- [Kuaishou account videos API: $0.02 a call](./apis/kuaishou/users/videos/list.md)
- [Kuaishou video comments API: $0.002 a call](./apis/kuaishou/videos/comments/list.md)
- [Kuaishou comment replies API: $0.002 a call](./apis/kuaishou/videos/comments/replies/list.md)
- [Kuaishou video API: $0.002 a call](./apis/kuaishou/videos/get.md)
- [Kuaishou video search API: $0.02 a call](./apis/kuaishou/videos/search.md)

### LinkedIn Public Data & Ad Library API (2026): Profiles, Company Posts & Keyword Search (No Login) (8 endpoints)

- **[Platform overview](./apis/linkedin.md)** · **[MCP guide](./mcp/linkedin.md)**
- [LinkedIn ad API: $0.004 a call](./apis/linkedin/ads/get.md)
- [LinkedIn ad search API: $0.004 a call](./apis/linkedin/ads/search.md)
- [LinkedIn company API: $0.004 a call](./apis/linkedin/companies/get.md)
- [LinkedIn company posts API: $0.004 a call](./apis/linkedin/companies/posts/list.md)
- [LinkedIn post API: $0.004 a call](./apis/linkedin/posts/get.md)
- [LinkedIn post search API: $0.004 a call](./apis/linkedin/posts/search.md)
- [LinkedIn video transcript API: $0.006 a call](./apis/linkedin/posts/transcript/get.md)
- [LinkedIn profile API: $0.004 a call](./apis/linkedin/users/get.md)

### Meta Ad Library API: 5 endpoints, pay per call (5 endpoints)

- **[Platform overview](./apis/meta.md)** · **[MCP guide](./mcp/meta.md)**
- [Meta ad API: $0.004 a call](./apis/meta/ads/get.md)
- [Meta ad search API: $0.004 a call](./apis/meta/ads/search.md)
- [Meta ad transcript API: $0.006 a call](./apis/meta/ads/transcript/get.md)
- [Meta advertiser ads API: $0.004 a call](./apis/meta/advertisers/ads/list.md)
- [Meta advertiser search API: $0.004 a call](./apis/meta/advertisers/search.md)

### Pinterest API: 3 endpoints, pay per call (3 endpoints)

- **[Platform overview](./apis/pinterest.md)** · **[MCP guide](./mcp/pinterest.md)**
- [Pinterest board pins API: $0.004 a call](./apis/pinterest/boards/pins/list.md)
- [Pinterest pin API: $0.004 a call](./apis/pinterest/pins/get.md)
- [Pinterest search API: $0.004 a call](./apis/pinterest/pins/search.md)

### Reddit Data API (2026): Sitewide Keyword Search, Subreddit Hot/Rising Feeds, Comments & Video Transcripts (6 endpoints)

- **[Platform overview](./apis/reddit.md)** · **[MCP guide](./mcp/reddit.md)**
- [Reddit post comments API: $0.004 a call](./apis/reddit/posts/comments/list.md)
- [Reddit post API: $0.004 a call](./apis/reddit/posts/get.md)
- [Reddit post search API: $0.004 a call](./apis/reddit/posts/search.md)
- [Reddit video transcript API: $0.006 a call](./apis/reddit/posts/transcript/get.md)
- [Subreddit API: $0.004 a call](./apis/reddit/subreddits/get.md)
- [Subreddit posts API: $0.004 a call](./apis/reddit/subreddits/posts/list.md)

### Telegram API: 3 endpoints, pay per call (3 endpoints)

- **[Platform overview](./apis/telegram.md)** · **[MCP guide](./mcp/telegram.md)**
- [Telegram channel API: $0.002 a call](./apis/telegram/channels/get.md)
- [Telegram channel messages API: $0.002 a call](./apis/telegram/channels/posts/list.md)
- [Telegram message API: $0.002 a call](./apis/telegram/posts/get.md)

### Threads API: 5 endpoints, pay per call (5 endpoints)

- **[Platform overview](./apis/threads.md)** · **[MCP guide](./mcp/threads.md)**
- [Threads post API: $0.003 a call](./apis/threads/posts/get.md)
- [Threads post replies API: $0.003 a call](./apis/threads/posts/replies/list.md)
- [Threads post search API: $0.003 a call](./apis/threads/posts/search.md)
- [Threads profile API: $0.003 a call](./apis/threads/users/get.md)
- [Threads user posts API: $0.004 a call](./apis/threads/users/posts/list.md)

### Commercial TikTok Data API (2026): Search Videos by Region, Creators, Trends, Comments, Shop & EU Ads (15 endpoints)

- **[Platform overview](./apis/tiktok.md)** · **[MCP guide](./mcp/tiktok.md)**
- [TikTok ad API: $0.004 a call](./apis/tiktok/ads/get.md)
- [TikTok ad search API: $0.004 a call](./apis/tiktok/ads/search.md)
- [TikTok Shop product API: $0.004 a call](./apis/tiktok/shop/products/get.md)
- [TikTok Shop product reviews API: $0.004 a call](./apis/tiktok/shop/products/reviews/list.md)
- [TikTok Shop product search API: $0.004 a call](./apis/tiktok/shop/products/search.md)
- [TikTok Shop seller products API: $0.004 a call](./apis/tiktok/shop/sellers/products/list.md)
- [TikTok trending searches API: $0.002 a call](./apis/tiktok/trends/list.md)
- [TikTok profile API: $0.002 a call](./apis/tiktok/users/get.md)
- [TikTok account search API: $0.002 a call](./apis/tiktok/users/search.md)
- [TikTok account videos API: $0.002 a call](./apis/tiktok/users/videos/list.md)
- [TikTok video comments API: $0.002 a call](./apis/tiktok/videos/comments/list.md)
- [TikTok comment replies API: $0.002 a call](./apis/tiktok/videos/comments/replies/list.md)
- [TikTok video API: $0.002 a call](./apis/tiktok/videos/get.md)
- [TikTok video search API: $0.002 a call](./apis/tiktok/videos/search.md)
- [TikTok transcript API: $0.006 a call](./apis/tiktok/videos/transcript/get.md)

### WeChat Search API: 3 endpoints, pay per call (3 endpoints)

- **[Platform overview](./apis/wechat.md)** · **[MCP guide](./mcp/wechat.md)**
- [WeChat account search API: $0.02 a call](./apis/wechat/accounts/search.md)
- [WeChat Index API: $0.10 a call](./apis/wechat/index/history.md)
- [WeChat Search suggestions API: $0.10 a call](./apis/wechat/keywords/related.md)

### WeChat Channels Data API (2026): Creator Videos, Comments & Live Replays (7 endpoints)

- **[Platform overview](./apis/wechat_channels.md)** · **[MCP guide](./mcp/wechat_channels.md)**
- [WeChat Channels profile API: $0.02 a call](./apis/wechat_channels/users/get.md)
- [WeChat Channels live replays API: $0.05 a call](./apis/wechat_channels/users/live_replays/list.md)
- [WeChat Channels account videos API: $0.02 a call](./apis/wechat_channels/users/videos/list.md)
- [WeChat Channels video comments API: $0.02 a call](./apis/wechat_channels/videos/comments/list.md)
- [WeChat Channels comment replies API: $0.015 a call](./apis/wechat_channels/videos/comments/replies/list.md)
- [WeChat Channels video API: $0.02 a call](./apis/wechat_channels/videos/get.md)
- [WeChat Channels video search API: $0.02 a call](./apis/wechat_channels/videos/search.md)

### WeChat Official Accounts API (2026): Article Search, Full Text, Reads & Comments (8 endpoints)

- **[Platform overview](./apis/wechat_mp.md)** · **[MCP guide](./mcp/wechat_mp.md)**
- [WeChat Official Account articles API: $0.02 a call](./apis/wechat_mp/accounts/articles/list.md)
- [WeChat Official Account profile API: $0.02 a call](./apis/wechat_mp/accounts/get.md)
- [WeChat account owner API: $0.10 a call](./apis/wechat_mp/accounts/owner/get.md)
- [WeChat article comments API: $0.02 a call](./apis/wechat_mp/articles/comments/list.md)
- [WeChat article comment replies API: $0.02 a call](./apis/wechat_mp/articles/comments/replies/list.md)
- [WeChat article full text API: $0.02 a call](./apis/wechat_mp/articles/get.md)
- [WeChat article search API: $0.02 a call](./apis/wechat_mp/articles/search.md)
- [WeChat article reads and engagement API: $0.02 a call](./apis/wechat_mp/articles/stats.md)

### Weibo Data API (2026): Real-Time Keyword Search, Comments & Hot Search (8 endpoints)

- **[Platform overview](./apis/weibo.md)** · **[MCP guide](./mcp/weibo.md)**
- [Weibo comment replies API: $0.002 a call](./apis/weibo/comments/replies/list.md)
- [Weibo post comments API: $0.002 a call](./apis/weibo/posts/comments/list.md)
- [Weibo post API: $0.002 a call](./apis/weibo/posts/get.md)
- [Weibo realtime search API: $0.003 a call](./apis/weibo/posts/search.md)
- [Weibo trending searches API: $0.002 a call](./apis/weibo/trends/list.md)
- [Weibo user profile API: $0.002 a call](./apis/weibo/users/get.md)
- [Weibo user posts API: $0.002 a call](./apis/weibo/users/posts/list.md)
- [Weibo account search API: $0.002 a call](./apis/weibo/users/search.md)

### X (Twitter) Data API (2026): Search, Full Threads, Quotes, Lists, Communities & X Articles From $0.0003 (21 endpoints)

- **[Platform overview](./apis/x.md)** · **[MCP guide](./mcp/x.md)**
- [X community API: $0.002 a call](./apis/x/communities/get.md)
- [X community members API: $0.002 a call](./apis/x/communities/members/list.md)
- [X community posts API: $0.002 a call](./apis/x/communities/posts/list.md)
- [X list followers API: $0.002 a call](./apis/x/lists/followers/list.md)
- [X list members API: $0.002 a call](./apis/x/lists/members/list.md)
- [X list posts API: $0.002 a call](./apis/x/lists/posts/list.md)
- [X article API: $0.002 a call](./apis/x/posts/article/get.md)
- [X post API: $0.002 a call](./apis/x/posts/get.md)
- [X post quotes API: $0.0003 per item](./apis/x/posts/quotes/list.md)
- [X post replies API: $0.002 a call](./apis/x/posts/replies/list.md)
- [X post retweeters API: $0.002 a call](./apis/x/posts/retweeters/list.md)
- [X post search API: $0.005 a call](./apis/x/posts/search.md)
- [X thread API: $0.0003 per item](./apis/x/posts/thread/list.md)
- [X video transcript API: $0.006 a call](./apis/x/posts/transcript/get.md)
- [X trends API: $0.009 a call](./apis/x/trends/list.md)
- [X user followers API: $0.002 a call](./apis/x/users/followers/list.md)
- [X user following API: $0.002 a call](./apis/x/users/following/list.md)
- [X profile API: $0.002 a call](./apis/x/users/get.md)
- [X user mentions API: $0.0003 per item](./apis/x/users/mentions/list.md)
- [X account posts API: $0.002 a call](./apis/x/users/posts/list.md)
- [X account search API: $0.0004 per item](./apis/x/users/search.md)

### Xiaohongshu (RedNote) Data API (2026): Search Notes, Comments, Likes & PGY (22 endpoints)

- **[Platform overview](./apis/xiaohongshu.md)** · **[MCP guide](./mcp/xiaohongshu.md)**
- [Xiaohongshu note comments API: $0.02 a call](./apis/xiaohongshu/notes/comments/list.md)
- [Xiaohongshu comment replies API: $0.02 a call](./apis/xiaohongshu/notes/comments/replies/list.md)
- [Xiaohongshu note API: from $0.02 a call](./apis/xiaohongshu/notes/get.md)
- [Xiaohongshu note search API: $0.04 a call](./apis/xiaohongshu/notes/search.md)
- [PGY blogger daily figures API: $0.04 a call](./apis/xiaohongshu/pgy/creators/costs/history.md)
- [PGY blogger follower profile API: $0.04 a call](./apis/xiaohongshu/pgy/creators/followers/get.md)
- [PGY blogger follower history API: $0.04 a call](./apis/xiaohongshu/pgy/creators/followers/history.md)
- [PGY blogger follower quality API: $0.04 a call](./apis/xiaohongshu/pgy/creators/followers/metrics.md)
- [PGY blogger profile API: $0.04 a call](./apis/xiaohongshu/pgy/creators/get.md)
- [PGY blogger overview API: $0.04 a call](./apis/xiaohongshu/pgy/creators/metrics.md)
- [PGY blogger notes API: $0.04 a call](./apis/xiaohongshu/pgy/creators/notes/list.md)
- [PGY blogger note performance API: $0.04 a call](./apis/xiaohongshu/pgy/creators/performance.md)
- [PGY blogger search API: $0.04 a call](./apis/xiaohongshu/pgy/creators/search.md)
- [PGY similar bloggers API: $0.04 a call](./apis/xiaohongshu/pgy/creators/similar/list.md)
- [PGY keyword daily index API: $0.04 a call](./apis/xiaohongshu/pgy/keywords/history.md)
- [PGY keyword overview API: $0.04 a call](./apis/xiaohongshu/pgy/keywords/metrics.md)
- [PGY related keywords API: $0.04 a call](./apis/xiaohongshu/pgy/keywords/related.md)
- [PGY note figures API: $0.04 a call](./apis/xiaohongshu/pgy/notes/get.md)
- [PGY trending notes API: $0.04 a call](./apis/xiaohongshu/pgy/notes/trending.md)
- [Xiaohongshu creator profile API: $0.02 a call](./apis/xiaohongshu/users/get.md)
- [Xiaohongshu creator notes API: $0.02 a call](./apis/xiaohongshu/users/notes/list.md)
- [Xiaohongshu account search API: $0.02 a call](./apis/xiaohongshu/users/search.md)

### YouTube Data API (2026): Search Videos, Channels, Nested Comment Replies & Public Transcripts ($0.002) (8 endpoints)

- **[Platform overview](./apis/youtube.md)** · **[MCP guide](./mcp/youtube.md)**
- [YouTube channel API: $0.002 a call](./apis/youtube/channels/get.md)
- [YouTube channel search API: $0.002 a call](./apis/youtube/channels/search.md)
- [YouTube channel videos API: $0.002 a call](./apis/youtube/channels/videos/list.md)
- [YouTube video comments API: $0.002 a call](./apis/youtube/videos/comments/list.md)
- [YouTube comment replies API: $0.002 a call](./apis/youtube/videos/comments/replies/list.md)
- [YouTube video API: $0.002 a call](./apis/youtube/videos/get.md)
- [YouTube video search API: $0.002 a call](./apis/youtube/videos/search.md)
- [YouTube transcript API: $0.006 a call](./apis/youtube/videos/transcript/get.md)

### Zhihu Data API (2026): Search Questions & Answers, Full Text, Comments & Hot List (10 endpoints)

- **[Platform overview](./apis/zhihu.md)** · **[MCP guide](./mcp/zhihu.md)**
- [Zhihu answer comments API: $0.002 a call](./apis/zhihu/answers/comments/list.md)
- [Zhihu answer API: $0.002 a call](./apis/zhihu/answers/get.md)
- [Zhihu comment replies API: $0.002 a call](./apis/zhihu/comments/replies/list.md)
- [Zhihu search API: $0.002 a call](./apis/zhihu/posts/search.md)
- [Zhihu question answers API: $0.002 a call](./apis/zhihu/questions/answers/list.md)
- [Zhihu question API: $0.002 a call](./apis/zhihu/questions/get.md)
- [Zhihu hot list API: $0.002 a call](./apis/zhihu/trends/list.md)
- [Zhihu user answers API: $0.002 a call](./apis/zhihu/users/answers/list.md)
- [Zhihu profile API: $0.002 a call](./apis/zhihu/users/get.md)
- [Zhihu account search API: $0.002 a call](./apis/zhihu/users/search.md)

