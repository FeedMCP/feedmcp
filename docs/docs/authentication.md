---
title: "Authentication | FeedMCP docs"
description: "OAuth sign-in and API keys, spend caps and keeping keys safe."
canonical: "https://feedmcp.com/docs/authentication/"
---
[Docs](../docs.md)


# Authentication

There are two ways to authenticate; both bill the same balance per call:

| Method | Best for | How |
| --- | --- | --- |
| OAuth 2.1 sign-in | ChatGPT and Claude connectors, other MCP clients with OAuth | Add `https://api.feedmcp.com/mcp`, sign in to FeedMCP in the browser and click Allow |
| API Key | Claude Code, Cursor, Codex, scripts, the HTTP API | Header `Authorization: Bearer fmk_live_…` |

## OAuth

Without credentials a client can connect to the MCP URL and use the free `find` and `describe` tools; `call` and `account` answer 401 with `WWW-Authenticate: Bearer resource_metadata="https://api.feedmcp.com/.well-known/oauth-protected-resource/mcp"`. The client finds the authorization server (`https://api.feedmcp.com/.well-known/oauth-authorization-server`), registers itself (`POST /oauth/register`), opens the consent page and exchanges the code with PKCE (S256) for an access token. Access tokens start with `fmo_`, last an hour and are renewed with a refresh token; on MCP and the `/v1` endpoints they are billed exactly like an API key. Each authorization shows up on the [API keys page](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs) as "OAuth" and can be revoked at once. Full details for agents: [auth.md](https://feedmcp.com/auth.md).

**Connected, but never asked to sign in?** Some clients show a sign-in button only when the connection is refused. Use `https://api.feedmcp.com/mcp/login` instead: it asks for sign-in as soon as the client connects. Everything else is the same, and API keys work too.

## API Key

Send your API key in a header on every request:

```http
Authorization: Bearer fmk_live_…
```

## Rules

- Keys start with `fmk_live_` and are shown once, at creation.
- **Never put a key in a URL**, front-end code or a repository.
- Up to 10 keys per account (OAuth authorizations do not count); revoke any at any time.
- Each key can have a **spend cap**; past it, calls return `key_spend_cap_reached`. Give each AI, script and teammate its own key.
- The catalog, prices and status need no key.

## Endpoints that need no key

| URL | What |
| --- | --- |
| `GET https://api.feedmcp.com/v1/catalog` | Every endpoint with parameters and price |
| `GET https://api.feedmcp.com/v1/catalog/prices` | Price list |
| `GET https://api.feedmcp.com/v1/catalog/search?q=…` | Find endpoints in plain words |
| `GET https://api.feedmcp.com/v1/catalog/status` | Platform status |

---

HTML version: https://feedmcp.com/docs/authentication/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs
