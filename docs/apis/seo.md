---
title: "SEO Data API: Ranking Keywords, Keyword Gap, Backlinks & Bulk Search Volume | FeedMCP"
description: "SEO data API & hosted MCP: ranking keywords, top pages, organic competitors, keyword gaps, backlinks, referring domains and anchor text for any website, plus bulk volume, difficulty, long-tail keywords and AI prompt volume in 94 countries. No subscription, pay per call, $0.10 trial."
canonical: "https://feedmcp.com/apis/seo/"
---
[Data APIs](../apis.md) / SEO Keywords & Backlinks


# SEO data API: ranking keywords, keyword gaps, backlinks and bulk keyword data

Pass a domain to see which keywords it ranks for on Google, which pages bring traffic, who competes for the same keywords, which ones a competitor has and it does not, and who links to it. Pass a list of keywords to get volume, difficulty and bids for up to 100 at once, or how often people ask AI about them. From **$0.0465 a call**, pay per call, **failed calls are free**.

## The 10 endpoints

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Keywords a website ranks for](https://feedmcp.com/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The keywords a website ranks for on Google, those that bring the most traffic first: position, ranking page, estimated traffic, search volume, difficulty, cost per click and intent, by country, 100 a page, page by page | $0.1008 |
| [Top pages of a website](https://feedmcp.com/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Which pages of a website get traffic from Google: the 100 that rank for the most keywords, each with estimated monthly traffic, its ad value, keywords in the top 3 and top 10, and keywords gained, up and down, by country | $0.0698 |
| [Organic competitors of a website](https://feedmcp.com/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Up to 50 websites that rank on Google for the same keywords as yours: shared keywords, average position, all their ranking keywords, estimated monthly traffic and its ad value, by country | $0.0465 |
| [Keyword gap with a competitor](https://feedmcp.com/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Compare your website with a competitor: keywords they rank for and you do not, or keywords you both rank for, up to 100, those that bring them the most traffic first, with search volume, difficulty, cost per click, intent and both positions | $0.0543 |
| [Backlinks in detail](https://feedmcp.com/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Who links to a website or a single page: up to 100 linking sites, one link each, with the source page, anchor text, dofollow or not, first and last seen, how strong the source is and a spam score | $0.0775 |
| [Referring domains of a website](https://feedmcp.com/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Which websites link to a website: the 100 strongest, each with its links, linking pages, nofollow pages, spam score and when it was first seen | $0.062 |
| [Anchor text of a website](https://feedmcp.com/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The words others use to link to a website: up to 100 anchors, each with its links, the websites using it, nofollow websites, spam score and when it was first seen | $0.062 |
| [Keyword volume and difficulty in bulk](https://feedmcp.com/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Figures for up to 100 keywords in one call: monthly searches, difficulty (0–100), cost per click, ad competition, bid range, intent and the last 12 months, by country. One keyword costs the same as 100 | $0.0698 |
| [Long-tail keyword suggestions](https://feedmcp.com/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Up to 100 searches that contain your keyword, the most searched first, each with monthly searches, difficulty, cost per click, intent and the last 12 months, by country | $0.0698 |
| [AI prompt volume](https://feedmcp.com/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | About how often people in the US ask AI assistants about your keywords each month, up to 100 in one call, with the last 12 months. Use it to choose keywords for GEO. The figures are estimates | $0.0558 |

## How to call it

```bash
curl -G "https://api.feedmcp.com/v1/seo/domains/keywords/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "domain=nike.com"
```

The [endpoint page](https://feedmcp.com/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) lists every field it returns.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [SEO Keywords & Backlinks MCP server guide](https://feedmcp.com/mcp/seo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Which keywords bring this competitor its US traffic? List the top 100 and mark those with difficulty under 30."
- "Compared with this competitor, which keywords is my website missing? Pick the 20 most worth writing about."
- "Who links to this website? Point out the links with a high spam score."
- "Get volume, difficulty and cost per click for these 100 keywords and group them by topic."
- "Which of these keywords do people ask AI about most?"

## Questions

### What does it cost?

From $0.0465 a call; each endpoint has its own price, listed above. Bad parameters, platform errors and timeouts are free. A lookup that finds no data is still charged for Keywords a website ranks for; Top pages of a website; Backlinks in detail; Keyword volume and difficulty in bulk; Long-tail keyword suggestions; AI prompt volume. New accounts get trial credit, no card needed.

### Do I need a subscription to an SEO tool?

No. Pay per call; a FeedMCP API key is all you need.

### Do I have to own the website?

No. Competitor websites work too.

### Can I look up a subdomain on its own?

No. Pass the main domain; its subdomains are counted in. For links to a single page, pass its address as `url` to Backlinks in detail.

### How often is the data updated?

Keyword figures carry `updated_at`, and backlinks say when they were first and last seen. Most keywords were updated within the last month or two.

### What timeout should I set?

60 seconds. Most calls take a few seconds to twenty; a few take longer.

---

HTML version: https://feedmcp.com/apis/seo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/seo/](https://feedmcp.com/apis/seo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
