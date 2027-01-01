---
title: "AI answer MCP Server: 14 Endpoints for AI Agents | FeedMCP"
description: "AI answer remote MCP server for Claude Code, Cursor & Codex: 14 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/ai_answers/"
---
[MCP](../mcp.md) / [AI answer](../apis/ai_answers.md)


# AI Answer MCP Server: Let Your Agent Ask ChatGPT, Gemini & Perplexity

Connect the **AI answer MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **14 AI answer endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no accounts with these AIs needed.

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

## 2. All 14 AI answer endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [ChatGPT answer and sources](https://feedmcp.com/apis/ai_answers/chatgpt/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ai_answers.chatgpt.get` | Ask ChatGPT a question and get the full answer plus the pages it cites and the links in the answer. See whether your brand is mentioned and which sites the AI relies on | $0.006 |
| [Google AI Overview answer and sources](https://feedmcp.com/apis/ai_answers/google_ai_overview/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ai_answers.google_ai_overview.get` | Ask Google AI Overview a question and get the full answer plus the sources it cites; if the search shows no AI Overview you are told so and not charged. See whether your brand is mentioned and which sites the AI relies on | $0.006 |
| [Google AI Mode answer and sources](https://feedmcp.com/apis/ai_answers/google_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ai_answers.google_ai_mode.get` | Ask Google AI Mode a question and get the full answer plus the pages it cites. See whether your brand is mentioned and which sites the AI relies on | $0.006 |
| [Gemini answer and sources](https://feedmcp.com/apis/ai_answers/gemini/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ai_answers.gemini.get` | Ask Gemini a question and get the full answer plus the pages it cites. See whether your brand is mentioned and which sites the AI relies on | $0.006 |
| [Perplexity answer and sources](https://feedmcp.com/apis/ai_answers/perplexity/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ai_answers.perplexity.get` | Ask Perplexity a question and get the full answer plus the pages it cites. See whether your brand is mentioned and which sites the AI relies on | $0.006 |
| [Copilot answer and sources](https://feedmcp.com/apis/ai_answers/copilot/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ai_answers.copilot.get` | Ask Copilot a question and get the full answer plus the pages it cites. See whether your brand is mentioned and which sites the AI relies on | $0.006 |
| [Bing AI Mode answer and sources](https://feedmcp.com/apis/ai_answers/bing_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ai_answers.bing_ai_mode.get` | Ask Bing AI Mode a question and get the full answer plus the pages it cites. See whether your brand is mentioned and which sites the AI relies on | $0.003 |
| [Claude answer and sources](https://feedmcp.com/apis/ai_answers/claude/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ai_answers.claude.get` | Ask Claude a question and get the full answer plus the pages it cites when it searches the web. See whether your brand is mentioned and which sites the AI relies on. This is the website | $0.0145 |
| [Grok answer and sources](https://feedmcp.com/apis/ai_answers/grok/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ai_answers.grok.get` | Ask Grok a question and get the full answer plus the pages it used and the searches it ran. See whether your brand is mentioned and which sites the AI relies on. This is the website | $0.0081 |
| [Meta AI answer and sources](https://feedmcp.com/apis/ai_answers/meta_ai/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ai_answers.meta_ai.get` | Ask Meta AI a question and get the full answer plus the pages it cites. See whether your brand is mentioned and which sites the AI relies on. This is the assistant behind Facebook and Instagram, asked on its website | $0.007 |
| [Doubao answer and sources](https://feedmcp.com/apis/ai_answers/doubao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ai_answers.doubao.get` | Ask Doubao a question and get the full answer plus the pages it used and the searches it ran. See whether your brand is mentioned and which sites the AI relies on. This is the website, not signed in | $0.0116 |
| [DeepSeek answer and sources](https://feedmcp.com/apis/ai_answers/deepseek/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ai_answers.deepseek.get` | Ask DeepSeek a question and get the full answer plus the pages it cites. See whether your brand is mentioned and which sites the AI relies on. This is the website, not the official API | $0.0355 |
| [Yuanbao answer and sources](https://feedmcp.com/apis/ai_answers/yuanbao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ai_answers.yuanbao.get` | Ask Yuanbao a question and get the full answer plus the pages it cites and the videos shown with it. See whether your brand is mentioned and which sites the AI relies on. This is the website | $0.0355 |
| [Qwen answer and sources](https://feedmcp.com/apis/ai_answers/qwen/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ai_answers.qwen.get` | Ask Qwen a question and get the full answer plus the pages it used and the searches it ran. See whether your brand is mentioned and which sites the AI relies on. This is the website | $0.0116 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all AI answer endpoints and their prices" (free)
- "Ask ChatGPT and Perplexity which robot vacuum is best for a small apartment, and table the brands and the sites they cite"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the AI answer MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Do I need my own ChatGPT or Gemini account?

No. FeedMCP asks the question and brings back the answer with the pages it cites.

### Which AI clients work with the AI answer MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [AI answer HTTP API docs](https://feedmcp.com/apis/ai_answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/ai_answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
