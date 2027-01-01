---
title: "Changelog | FeedMCP"
description: "Current pricing, new endpoints and product updates."
canonical: "https://feedmcp.com/changelog/"
---
# Changelog

## Current pricing (price book 11)

Rates start at $0.003 per call or $0.0005 per item. Some endpoints may automatically use a higher backup tier. [See all current rates and backup tiers](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)

## 2027-01-01 · New SEO section: Google rankings, keywords, backlinks, website traffic and page audits

30 new endpoints. Google Search: organic results, up to the top 30 in one call, plus People Also Ask, related searches and bulk search volume. Keywords: volume and difficulty in bulk, long-tail suggestions, AI prompt volume, and keyword data from Ahrefs and Semrush. Websites: ranking keywords, top pages, organic competitors, keyword gaps, backlinks, referring domains and anchor text, website overviews from Ahrefs and Semrush, and traffic, audience and similar sites from Similarweb. Google Trends: interest over time, keyword comparison, interest by region, related queries, trending searches and autocomplete. Pages: an SEO audit and a speed test. Some endpoints charge for a lookup that finds no data; their pages say so. New objects cover keywords, backlinks, anchor text, search results, interest over time and more. 311 endpoints on 45 platforms in all.

## 2027-01-01 · AI answers: DeepSeek, Yuanbao, Claude, Grok and Meta AI

5 new endpoints send your question to the DeepSeek, Yuanbao, Claude, Grok or Meta AI website and return the full answer with its sources; no answer, no charge. Meta AI takes about 30 seconds, Claude about 45, Grok 60 to 90, Yuanbao about two minutes, and DeepSeek seven to nine, so submit first and collect later. Claude gives no sources when it answers without searching the web. Grok also returns the searches it ran. 281 endpoints on 38 platforms in all.

## 2027-01-01 · AI answers: Doubao and Qwen

2 new endpoints send your question to the Doubao or Qwen website and return the full answer, the pages it used and the searches it ran; no answer, no charge. Qwen usually takes about 30 seconds; Doubao, asked without signing in, takes 30 seconds to four minutes. The AI answer object gains a `search_queries` field, empty for the other AIs for now. 276 endpoints on 38 platforms in all.

## 2027-01-01 · 8 e-commerce endpoints: Shopee, Taobao search, Dewu search and more

8 new endpoints: Shopee product search, product content with variants, and buyer reviews you can filter by stars, in Singapore, Malaysia, Thailand, the Philippines, Vietnam, Indonesia, Taiwan, Brazil and more; Taobao and Tmall product search with price after coupon and list price; Dewu search and price by size from its international store, in Korean won; everything a JD.com shop sells; and what a 1688 factory sells, with price tiers and units sold in the last year. Empty results are free. 274 endpoints on 38 platforms in all.

## 2027-01-01 · 9 e-commerce endpoints: Taobao products, Douyin product search and more

9 new endpoints: Taobao and Tmall product details with the price and stock of every variant; Douyin product search; Xiaohongshu product reviews; price, stock and purchase limit of every JD.com variant, billed per variant; a Pinduoduo subsidy check for up to 50 products at once; Xianyu seller listings and trending searches; Amazon US stock levels; and the TikTok Shop category list. Empty results are free. 266 endpoints on 37 platforms in all.

## 2026-12-31 · Bing AI Mode, and faster answers from ChatGPT, Gemini and Google AI Mode

1 new endpoint sends your question to Bing AI Mode and returns the full answer with the pages it cites. You can pick the country and language; most answers take 20 to 30 seconds, and no answer means no charge. ChatGPT now answers in about 30 seconds instead of five to six minutes, and Gemini and Google AI Mode usually finish within 30, with sources that point to the exact page. These three and Google AI Overview also retry on a second route at the same price when the first one has no answer. 257 endpoints on 36 platforms in all.

## 2026-12-31 · 6 e-commerce endpoints: TikTok Shop best sellers, 1688 factory search, Dewu prices and more

6 new endpoints: TikTok Shop best sellers (Mexico, Japan and six Southeast Asian countries), category products and creators; Kuaishou best sellers; 1688 factory search by product, with floor area, staff and fulfilment rate; and Dewu product prices, with the lowest, highest and retail price, style code and every size. Empty results are free. 256 endpoints on 36 platforms in all.

## 2026-12-31 · 9 e-commerce endpoints: store offers, price history, shop catalogs and Shopify

9 new endpoints: store offers, buyer reviews and a year of price history on Google Shopping; seller offers and a seller’s whole catalog on Amazon US; Walmart product details and category products; Etsy shop listings; and Shopify store products, which lists everything a store sells from its address. Empty results are free. 250 endpoints on 35 platforms in all.

## 2026-12-31 · Google Shopping, Amazon price history, JD.com product details and 1688 reviews

4 new endpoints: Google Shopping search, which compares prices across stores for one keyword in 42 countries and regions; Amazon price history, one row a day with the lowest and highest price on record; JD.com product details with price, stock, specs and the product ID of every variant; and 1688 product reviews, which you can narrow to negative ones or ones with photos. Empty results are free. 241 endpoints on 34 platforms in all.

## 2026-12-31 · GEO: answers and sources from ChatGPT, Gemini, Perplexity and three more AIs

6 new endpoints send one question to ChatGPT, Google AI Overview, Google AI Mode, Gemini, Perplexity or Copilot and return the full answer with the sources it cites, as a new `answer` object. Slow answers come back as `processing` with a `task_id` to collect them later; you pay only when the answer arrives, once per answer.

## 2026-12-31 · E-commerce data: Amazon, eBay, Etsy, Temu, AliExpress, Walmart, JD.com, 1688 and more

37 new endpoints: Amazon product search, details, reviews, best sellers and category products; AliExpress search, details and reviews; Walmart search and reviews; Alibaba.com search and details; eBay search, sold listings and item details; Etsy and Temu search and details; Facebook Marketplace search and details; JD.com product search, reviews and description images; 1688 product search, details, image search, shops, shop products and factory profiles; Pinduoduo search and shop products; Xianyu search and details; Xiaohongshu shop search and details; and Douyin shop product details. They use the existing Product and Comment objects, plus a new `shop` object for shops and factories. No results, removed products and products without reviews are free.

## 2026-12-24 · An MCP address that requires sign-in first

Some clients connect to `https://api.feedmcp.com/mcp` without ever offering a sign-in. They can now use `https://api.feedmcp.com/mcp/login`, which asks the user to sign in to FeedMCP in the browser as soon as it connects. Tools and prices are the same, and API keys work too. The original address keeps working.

## 2026-12-15 · Automatic routing and spending limits

Some endpoints switch routes automatically. Trial accounts may use a priority route first. Set a spending limit with `X-Max-Price` over HTTP or `max_price` over MCP. Cross-platform search bills only platforms that respond successfully.

## 2026-12-11 · Backup route for Xiaohongshu note details

Xiaohongshu note details (`xiaohongshu.notes.get`) support fallback routing. When a higher backup tier is used, `meta.billing.route` is `backup`.

## 2026-11-21 · OAuth sign-in for MCP

Adding FeedMCP as a connector in ChatGPT or Claude now only needs `https://api.feedmcp.com/mcp`: sign in to FeedMCP in the browser and click Allow, no API key to copy. Built to the MCP authorization spec: OAuth 2.1 authorization code with PKCE (S256), dynamic client registration and rotating refresh tokens. Authorizations are listed on the API keys page of the console and can be revoked any time. **Heads-up**: `/mcp` now needs a sign-in or a key and answers 401 without one (find and describe used to work anonymously); API-key setups are unchanged.

## 2026-11-20 · Video transcripts

7 new endpoints: video transcripts for YouTube, TikTok, Instagram, X, LinkedIn, Reddit and Meta ads. A new Transcript object with the full text, timed segments and the source (platform captions or AI). AI transcription covers videos up to two minutes; longer ones return the new error `video_too_long`, free of charge; no transcript returns not found, also free. 193 endpoints on 21 platforms in all.

## 2026-11-20 · Per-item billing for X endpoints

X quotes, mentions, threads and account searches support per-item billing. The `meta.billing` object includes `unit`, `items` and `price_per_item`. Look for `unit: "item"` in `prices.json`.

## 2026-11-20 · X quotes, mentions, threads, articles and account search

5 new endpoints: quotes of a post, mentions of an account, the whole thread, full X Articles and account search. 186 endpoints on 21 platforms in all.

## 2026-11-20 · X followers, retweeters, communities and lists

9 new endpoints: followers and following, post retweeters, community profile, members and posts, and List posts, members and followers. 181 endpoints on 21 platforms in all.

## 2026-11-20 · WeChat Search, WeChat Index and account owners

8 new endpoints: WeChat article search, Channels video search, WeChat account search (Official Accounts, service accounts, Channels and mini programs), WeChat Index, search suggestions, account owners, Channels comment replies and live replays. A new WeChat Search platform. 172 endpoints on 21 platforms in all.

## 2026-11-20 · Douyin Ocean Engine index

9 new endpoints: keyword daily index, related words, keyword audience, live topics, high-index videos, creator core figures, creator audience, creator top videos, and Douyin account daily figures. Breakdowns gain TGI; Douyin accounts and Xingtu creators gain the numeric uid. 164 endpoints on 20 platforms in all.

## 2026-11-20 · Xiaohongshu PGY creator data

15 new endpoints: PGY blogger search, profiles, overview, note performance, daily figures, follower profile, follower quality, follower history, note cases, similar bloggers, note figures, trending notes, and keyword overview, daily index and related words. 155 endpoints on 20 platforms in all.

## 2026-11-20 · Douyin Xingtu creator data

12 new endpoints: Douyin account to Xingtu ID, creator search, profiles, rates, follower and viewer profiles, performance, cost estimates, content mix, videos, similar creators and video reports. Four new objects: Creator, Rate, Breakdown and Stats. 140 endpoints on 20 platforms in all.

## 2026-11-20 · Comment replies and account search

19 new endpoints. Comment replies on TikTok, Douyin, Xiaohongshu, Kuaishou, Zhihu, Weibo, Instagram, Bilibili, YouTube and WeChat articles; account search on TikTok, Douyin, Xiaohongshu, Kuaishou, Zhihu, Weibo, Instagram, YouTube channels and Bilibili. Account IDs from search go straight into the profile and post endpoints. YouTube comments gain `replies_token` for fetching replies. 128 endpoints on 20 platforms in all.

## 2026-11-20 · TikTok Ads Library and TikTok Shop

6 new endpoints: TikTok Ads Library (ads shown in Europe) search and ads; TikTok Shop product search, products, reviews and shop products. A new Product object; reviews use the Comment object with stars, variant, photos and verified purchase. 109 endpoints on 20 platforms in all.

## 2026-11-20 · Ad libraries: Meta, Google and LinkedIn

9 new endpoints: Meta Ad Library search, advertiser ads, ads and advertiser search; Google Ads Transparency advertiser ads, ads and advertiser search; LinkedIn Ad Library search and ads. A new Ad object gives all three libraries the same fields. 103 endpoints on 20 platforms in all.

## 2026-11-20 · Reddit, LinkedIn, Facebook and Pinterest

18 new endpoints: Reddit search, subreddit posts, posts, comments and subreddits; LinkedIn post search, posts, profiles, companies and company posts; Facebook pages, page posts, posts and comments; Pinterest search, pins and boards; Threads user posts. 94 endpoints on 18 platforms in all.

## 2026-11-20 · Threads, Telegram, Kuaishou, WeChat Channels and Zhihu

25 new endpoints: Threads posts, replies, profiles and search; Telegram public channels and messages; Kuaishou videos, comments, accounts, search and trending; WeChat Channels accounts, videos and comments; Zhihu questions, answers, comments, users, search and the hot list. 76 endpoints on 14 platforms in all.

## 2026-11-20 · TikTok, YouTube, Instagram and X

23 new endpoints: TikTok videos, comments, accounts, search and trending; YouTube videos, comments, channels and search; Instagram profiles, posts, comments, hashtags and reels search; X posts, replies, accounts, search and trends. Same response shape as every other platform. An empty trending list is now free and treated as a platform error you can retry.

## 2026-11-19 · The first 28 endpoints

Xiaohongshu, Douyin, WeChat Official Accounts, Weibo and Bilibili: posts, comments, accounts, search and trending. One response and error shape; failures free; Idempotency-Key, X-Max-Price and key spend caps. The MCP server has four tools: find, describe, call and account.

---

HTML version: https://feedmcp.com/changelog/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site

---

> Live page: [https://feedmcp.com/changelog/](https://feedmcp.com/changelog/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
