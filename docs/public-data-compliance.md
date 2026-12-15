---
title: "Why FeedMCP Never Scrapes Behind a Login: Public-Only Social Data & Compliance | FeedMCP"
description: "Why FeedMCP is strictly public-data only: zero LinkedIn, X, Instagram or TikTok logins, zero session cookies, no personal contact scraping, and commercial-safe usage for SaaS & AI agents."
canonical: "https://feedmcp.com/public-data-compliance/"
---
# Why FeedMCP Never Scrapes Behind a Login

When engineering, analytics, and AI agent teams evaluate a social media API or MCP server, three questions decide security review: **Will this risk banning our LinkedIn/X/Instagram accounts? Is commercial SaaS use allowed? Does it touch private personal data?** FeedMCP is architected around one non-negotiable boundary: **publicly visible data only—no logins, no session cookies, and no browser automation on your accounts.**

## Hard boundary: what FeedMCP reads vs. strictly refuses

| Dimension | Supported (public-only) | Strictly refused |
| --- | --- | --- |
| Accounts & credentials | Cloud-hosted public reads using only a FeedMCP API key or OAuth 2.1 | Never asks for LinkedIn (`li_at`), X, Instagram, or TikTok logins or cookies |
| Data scope | Public posts, public profiles, public comments/replies, video transcripts, and 4 public Ad Libraries | Private accounts, behind-login feeds, direct messages, or paywalled content |
| Personal contact data | Brand, creator, and public content analytics | No personal phone numbers, personal emails, enrichment, or people-search |
| Write actions & automation | 100% read-only endpoints; zero automated posting, liking, or following | Fake engagement, mass DMs, bot farming, or bulk content republishing |

## Platform-by-platform transparency

| Platform | Public-only scope & transparency |
| --- | --- |
| LinkedIn | Public company pages, company posts, public profiles, LinkedIn Ad Library, and video transcripts; keyword post search queries a search-engine index of publicly indexed posts—**no LinkedIn login** required ([LinkedIn API](https://feedmcp.com/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)). |
| Instagram | Public Reels search, hashtag feeds, public profiles, comments/replies, and 2-minute AI Reel transcripts—**no creator OAuth grant** or Instagram login required ([Instagram API](https://feedmcp.com/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)). |
| TikTok | Regional video search, trends, creator videos, comments/replies, transcripts, TikTok Shop products & reviews, and EU Ads Library—**commercial SaaS and agency use permitted** ([TikTok API](https://feedmcp.com/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)). |
| YouTube | Public video search (without the official 100-search/day quota cap), channel uploads, comments & nested replies, and timed public captions ([YouTube API](https://feedmcp.com/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)). |
| X (Twitter) & Reddit | Public X search, full threads, quotes, Lists, Communities, X Articles, plus Reddit sitewide search, subreddit `hot`/`rising` feeds, and public comments—zero platform login required ([X API](https://feedmcp.com/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site), [Reddit API](https://feedmcp.com/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)). |
| 4 Public Ad Libraries | Meta Ad Library (plus video ad transcripts), Google Ads Transparency Center, LinkedIn Ad Library, and TikTok EU Ads Library all read official public ad-transparency disclosures. |

## Commercial use, data retention & spend safety

- **Clear commercial terms**: Competitive intelligence, market research, ad analytics, and commercial SaaS / AI agent products are explicitly permitted under our [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) and [Acceptable Use Policy](https://feedmcp.com/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).
- **Minimal retention**: Fetched content is kept only for 24 hours to support free `Idempotency-Key` replays and is never resold or used for advertising (see [Privacy Policy](https://feedmcp.com/privacy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)).
- **Built-in agent guardrails**: OAuth 2.1 dynamic registration, per-key spend caps, per-call `X-Max-Price`, `$0.00` on failed calls, and live availability monitoring on our [Status page](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) and [MCP Reference](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

## Questions

### Does FeedMCP require a LinkedIn, X, Instagram, or TikTok login or session cookie?

Never. All 193 FeedMCP endpoints run cloud-side against publicly visible data only. You never supply a LinkedIn login, `li_at` cookie, X/Instagram session token, or local Playwright browser—eliminating personal and company social account ban risk.

### Can I use FeedMCP data in a commercial SaaS product, agency workflow, or AI agent?

Yes. Commercial SaaS analytics, competitive intelligence, creative/ad library research, social listening, and autonomous AI agent workflows on public content are permitted under our [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) and [Acceptable Use Policy](https://feedmcp.com/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

### Why does FeedMCP refuse to scrape behind a login or return personal contact details?

Reading behind a login wall—private profiles, DMs, logged-in feeds, or personal emails and phone numbers—creates severe account-ban and privacy liability. Staying strictly public-only (public posts, profiles, comments, video captions, and public Ad Libraries) keeps customer accounts untouched and simplifies security and legal review.

### How does LinkedIn keyword post search work without a LinkedIn login?

Public company pages, company posts, public profiles, and the LinkedIn Ad Library read public endpoints directly; LinkedIn keyword post search (`/v1/linkedin/posts/search`) queries a search-engine index of publicly indexed LinkedIn posts so it stays 100% login-free.

### Does FeedMCP retain or resell the social data my app or agent fetches?

No. Beyond a 24-hour temporary cache solely to support free `Idempotency-Key` replays, FeedMCP does not store your fetched content and never sells or monetizes customer queries (see our [Privacy Policy](https://feedmcp.com/privacy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)).

---

HTML version: https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site

---

> Live page: [https://feedmcp.com/public-data-compliance/](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
