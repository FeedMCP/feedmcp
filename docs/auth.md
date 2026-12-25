# FeedMCP Authentication for AI Agents

FeedMCP (https://feedmcp.com) is a social media data MCP server and HTTP API covering 21 platforms (194 endpoints).

There are two ways to sign in. Both bill the same FeedMCP balance, per call, and failed calls are free:

| | OAuth 2.1 | API key |
|---|---|---|
| Best for | ChatGPT and Claude (web/desktop) connectors, any MCP client with OAuth | Claude Code, Cursor, Codex, Cherry Studio, scripts, Custom GPT Actions |
| What the user does | Adds `https://api.feedmcp.com/mcp`, signs in to FeedMCP in the browser, clicks Allow | Creates a key in https://feedmcp.com/console/keys/?utm_source=auth_md and pastes it into the client |
| Credential | Access token `fmo_…` (1 hour) + refresh token `fmr_…` (rotated) | `fmk_live_…`, until revoked |
| Spend control | Revoke in the console at any time | Per-key spend cap, revoke at any time |

## 1. Free endpoints (no authentication required)

Agents can discover endpoints, parameters, live prices and platform health without signing in:

- `GET https://api.feedmcp.com/v1/catalog` — full catalog, parameters and prices
- `GET https://api.feedmcp.com/v1/catalog/search?q=…` — natural-language endpoint search
- `GET https://api.feedmcp.com/v1/catalog/prices` — live price book
- `GET https://api.feedmcp.com/v1/catalog/status` — platform health status

On the MCP endpoint `https://api.feedmcp.com/mcp`, connecting, listing tools, `find` and `describe` also work without signing in; `call` and `account` need OAuth or a key. `https://api.feedmcp.com/mcp/login` has the same tools but needs OAuth or a key for every request.

## 2. OAuth 2.1 (MCP authorization)

FeedMCP follows the MCP authorization spec. A `call` or `account` request without credentials to `https://api.feedmcp.com/mcp` gets:

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: Bearer resource_metadata="https://api.feedmcp.com/.well-known/oauth-protected-resource/mcp"
```

Some clients offer a sign-in only when the connection itself is refused. For those, use `https://api.feedmcp.com/mcp/login`: every request without credentials gets the 401 above, with its own metadata at `https://api.feedmcp.com/.well-known/oauth-protected-resource/mcp/login`. Tokens and API keys work the same on both addresses.

- Protected resource metadata (RFC 9728): `https://api.feedmcp.com/.well-known/oauth-protected-resource/mcp` — resource `https://api.feedmcp.com/mcp`, authorization server `https://api.feedmcp.com`, scope `api`, bearer tokens in the `Authorization` header.
- Authorization server metadata (RFC 8414): `https://api.feedmcp.com/.well-known/oauth-authorization-server`
- Dynamic client registration (RFC 7591): `POST https://api.feedmcp.com/oauth/register` — public clients (`token_endpoint_auth_method: none`) and confidential clients (`client_secret_basic`, `client_secret_post`). Redirect URIs must be https, `http://localhost` / `http://127.0.0.1` (any port), or an app scheme.
- Authorization: `GET https://api.feedmcp.com/oauth/authorize` — `response_type=code`, PKCE `code_challenge_method=S256` required, optional `resource=https://api.feedmcp.com/mcp` or `https://api.feedmcp.com/mcp/login` (RFC 8707). The user signs in with the same email code as the console and sees a consent page.
- Token: `POST https://api.feedmcp.com/oauth/token` — `authorization_code` (with `code_verifier`) and `refresh_token` grants. Refresh tokens are rotated on every use.
- Revocation (RFC 7009): `POST https://api.feedmcp.com/oauth/revoke`
- Each authorization appears on https://feedmcp.com/console/keys/?utm_source=auth_md as an "OAuth" entry; revoking it stops its tokens immediately.

Access tokens work on `https://api.feedmcp.com/mcp`, `https://api.feedmcp.com/mcp/login` and the `https://api.feedmcp.com/v1/…` data endpoints, exactly like an API key.

## 3. API key (Bearer)

Data endpoints (`GET https://api.feedmcp.com/v1/…`) and the MCP endpoint accept an API key in the `Authorization` header:

```http
Authorization: Bearer fmk_live_…
```

- Keys start with `fmk_live_` and are shown once at creation.
- Never pass an API key in a URL query string, commit it to git, or print it to logs.
- Read the key from the `FEEDMCP_API_KEY` environment variable.

How a user obtains a key:

1. Visit https://feedmcp.com/console/keys/?utm_source=auth_md and sign in with an email verification code (new accounts receive $0.10 free trial credit, no card required).
2. Create a dedicated API key for this agent and set a **spend cap** (up to 10 keys per account; revocable at any time).
3. Export it as `FEEDMCP_API_KEY` or configure it as the `Authorization: Bearer fmk_live_…` header in the MCP client.

## 4. Spend safety & error handling

- Send `X-Max-Price: <usd>` (HTTP) or `max_price` (MCP) to refuse any call above your threshold (`price_above_max`, never charged).
- Send `Idempotency-Key` on retries so network retries are never charged twice within 24 hours.
- On `401 unauthorized`: with OAuth, refresh the token or run the authorization again; with a key, ask the user to configure `FEEDMCP_API_KEY` from https://feedmcp.com/console/keys/?utm_source=auth_md. `error="invalid_token"` in `WWW-Authenticate` means the credential was sent but is expired or revoked.
- On `402 insufficient_balance` or `402 key_spend_cap_reached`, stop immediately (do not loop) and show the user `top_up_url` (https://feedmcp.com/console/top-up/?utm_source=github-docs&utm_medium=docs&utm_campaign=auth).

## References

- Authentication docs: https://feedmcp.com/docs/authentication/?utm_source=github-docs&utm_medium=docs&utm_campaign=auth
- MCP setup: https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=auth
- Agent setup guide: https://feedmcp.com/agents.md
- OpenAPI spec: https://feedmcp.com/openapi.json
- API Catalog: https://feedmcp.com/.well-known/api-catalog
- MCP Server Card: https://feedmcp.com/.well-known/mcp/server-card.json
- Contact: support@feedmcp.com
