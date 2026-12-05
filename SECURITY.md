# Security Policy

## Supported Versions

The latest version of `FeedMCP/feedmcp` and its packages (including `@feedmcp/dsh`) receives security updates.

## Security Model

- FeedMCP (`https://api.feedmcp.com/mcp`) is a read-only public data service. It never writes to or modifies third-party social accounts.
- API keys (`FEEDMCP_API_KEY`) are read only from environment variables and sent over HTTPS via `Authorization: Bearer`. Never commit keys to source control or place them in URLs.

## Reporting a Vulnerability

Please report security issues privately via GitHub Security Advisories or by emailing `support@feedmcp.com`. Do not open public issues for suspected vulnerabilities.
