---
title: "Web Page SEO Audit & Speed Test API: Indexability, Tags, AI Crawlers & Core Web Vitals | FeedMCP"
description: "One endpoint checks indexability, title, description, canonical, structured data and whether robots.txt blocks GPTBot, ClaudeBot or PerplexityBot, and lists the issues; the other measures speed with Google Lighthouse. Pages that cannot be opened are free; $0.10 trial."
canonical: "https://feedmcp.com/apis/web/"
---
[Data APIs](../apis.md) / Web Page Checks


# Web page SEO audit and speed test API

Pass an address to check whether search engines can index the page, whether its title and tags have problems, and whether it blocks the crawlers of ChatGPT, Claude and Perplexity; then test how fast it loads with Google Lighthouse. Works for your own site, a client’s or a competitor’s. From **$0.003 a call**, pay per call, **no data, no charge**.

## The 2 endpoints

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Web page SEO audit](https://feedmcp.com/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Check the SEO of one web page: whether it can be indexed, title and description, canonical, h1, image alt text, link counts, structured data, social cards, hreflang, and whether robots.txt blocks Google or the crawlers of ChatGPT, Claude and Perplexity, with a list of issues by severity | $0.003 |
| [Web page speed test](https://feedmcp.com/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Test a web page live with Google Lighthouse: scores for performance, accessibility, best practices and SEO, load timings such as LCP, CLS and TBT, page weight, and the audits it fails. Mobile or desktop, usually a little over a minute | $0.0155 |

## How to call it

```bash
curl -G "https://api.feedmcp.com/v1/web/pages/audit/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "url=https://www.example.com/"
```

The [endpoint page](https://feedmcp.com/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) lists every field it returns.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Web Page Checks MCP server guide](https://feedmcp.com/mcp/web/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Check the SEO of this page and list what to fix, worst first."
- "Which of these 10 pages block the crawlers of ChatGPT or Claude?"
- "How fast does this page load on a phone, and which three things should I fix first?"
- "Compare my product page with this competitor page: title, description and structured data."

## Questions

### What does it cost?

From $0.003 a call; each endpoint has its own price, listed above. No data, bad parameters, platform errors and timeouts are free. New accounts get trial credit, no card needed.

### Do I have to own the site?

No. Only public pages are read, so competitor pages work too.

### Can it check a whole site?

One page per call. For a whole site, take the addresses from its sitemap and check them one by one; `robots_txt.sitemaps` in the audit gives the sitemap address.

### Does it run JavaScript?

The audit does not, so it sees what most AI crawlers see. The speed test opens the page in a real Chrome.

### What timeout should I set?

60 seconds. Most calls take a few seconds to twenty; a few take longer.

---

HTML version: https://feedmcp.com/apis/web/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/web/](https://feedmcp.com/apis/web/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
