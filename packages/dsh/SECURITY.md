# Security Policy

- `@feedmcp/dsh` connects over HTTPS to `https://api.feedmcp.com/mcp` for read-only public data queries.
- Credentials are read solely from `process.env.FEEDMCP_API_KEY` at runtime and never written to disk.
- Report vulnerabilities privately to `support@feedmcp.com` or via GitHub Security Advisories.
