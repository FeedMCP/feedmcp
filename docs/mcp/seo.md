---
title: "SEO Keywords & Backlinks MCP Server: Keywords & Backlinks for AI Agents | FeedMCP"
description: "SEO Keywords & Backlinks remote MCP server for Claude Code, Cursor & Codex: 10 endpoints from $0.0465/call, set up with one command."
canonical: "https://feedmcp.com/mcp/seo/"
---
[MCP](../mcp.md) / [SEO Keywords & Backlinks](../apis/seo.md)


# SEO Data MCP Server: Let Claude, Cursor & AI Agents Research Keywords and Backlinks

Connect the **SEO Keywords & Backlinks MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **10 SEO Keywords & Backlinks endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.0465/call**, failed calls free, no SEO tool account needed.

## 1. Add the MCP server to your AI

### Claude Code

```bash
claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp \
  --header "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Cursor (`~/.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "feedmcp": {
      "url": "https://api.feedmcp.com/mcp",
      "headers": {
        "Authorization": "Bearer fmk_live_YOUR_KEY"
      }
    }
  }
}
```

Need an API key? Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) for **$0.10 free trial credit** (no card) and create a spend-capped key for your agent. For WorkBuddy, DeepSeek, ChatGPT, Windsurf, Dify, n8n and OpenClaw, see all [15 AI client guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

## 2. All 10 SEO Keywords & Backlinks endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Keywords a website ranks for](https://feedmcp.com/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `seo.domains.keywords.list` | The keywords a website ranks for on Google, those that bring the most traffic first: position, ranking page, estimated traffic, search volume, difficulty, cost per click and intent, by country, 100 a page, page by page | $0.1008 |
| [Top pages of a website](https://feedmcp.com/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `seo.domains.pages.list` | Which pages of a website get traffic from Google: the 100 that rank for the most keywords, each with estimated monthly traffic, its ad value, keywords in the top 3 and top 10, and keywords gained, up and down, by country | $0.0698 |
| [Organic competitors of a website](https://feedmcp.com/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `seo.domains.competitors.list` | Up to 50 websites that rank on Google for the same keywords as yours: shared keywords, average position, all their ranking keywords, estimated monthly traffic and its ad value, by country | $0.0465 |
| [Keyword gap with a competitor](https://feedmcp.com/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `seo.domains.keyword_gap.list` | Compare your website with a competitor: keywords they rank for and you do not, or keywords you both rank for, up to 100, those that bring them the most traffic first, with search volume, difficulty, cost per click, intent and both positions | $0.0543 |
| [Backlinks in detail](https://feedmcp.com/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `seo.domains.backlinks.list` | Who links to a website or a single page: up to 100 linking sites, one link each, with the source page, anchor text, dofollow or not, first and last seen, how strong the source is and a spam score | $0.0775 |
| [Referring domains of a website](https://feedmcp.com/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `seo.domains.referring_domains.list` | Which websites link to a website: the 100 strongest, each with its links, linking pages, nofollow pages, spam score and when it was first seen | $0.062 |
| [Anchor text of a website](https://feedmcp.com/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `seo.domains.anchors.list` | The words others use to link to a website: up to 100 anchors, each with its links, the websites using it, nofollow websites, spam score and when it was first seen | $0.062 |
| [Keyword volume and difficulty in bulk](https://feedmcp.com/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `seo.keywords.metrics.list` | Figures for up to 100 keywords in one call: monthly searches, difficulty (0–100), cost per click, ad competition, bid range, intent and the last 12 months, by country. One keyword costs the same as 100 | $0.0698 |
| [Long-tail keyword suggestions](https://feedmcp.com/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `seo.keywords.suggestions.list` | Up to 100 searches that contain your keyword, the most searched first, each with monthly searches, difficulty, cost per click, intent and the last 12 months, by country | $0.0698 |
| [AI prompt volume](https://feedmcp.com/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `seo.keywords.ai_volume.list` | About how often people in the US ask AI assistants about your keywords each month, up to 100 in one call, with the last 12 months. Use it to choose keywords for GEO. The figures are estimates | $0.0558 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all SEO Keywords & Backlinks endpoints and their prices" (free)
- "Which keywords bring this competitor its US traffic? List the top 100 and mark those with difficulty under 30"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the SEO Keywords & Backlinks MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.0465/call with failed calls free.

### Do I need a subscription to an SEO tool?

No. Pay per call; a FeedMCP API key is all you need.

### Which AI clients work with the SEO Keywords & Backlinks MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [SEO Keywords & Backlinks HTTP API docs](https://feedmcp.com/apis/seo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/seo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
