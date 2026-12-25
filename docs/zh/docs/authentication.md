---
title: "认证和 Key | FeedMCP 文档"
description: "OAuth 登录和 API Key 两种认证方式、花费上限和保管方法。"
canonical: "https://feedmcp.com/zh/docs/authentication/"
---
[文档](../docs.md)


# 认证和 Key

有两种认证方式，都从同一个余额按次扣费：

| 方式 | 适合 | 怎么用 |
| --- | --- | --- |
| OAuth 2.1 登录 | ChatGPT、Claude 的连接器，其他支持 OAuth 的 MCP 客户端 | 只填 `https://api.feedmcp.com/mcp`，在浏览器里登录 FeedMCP 并点「允许」 |
| API Key | Claude Code、Cursor、Codex、脚本、HTTP 接口 | 请求头 `Authorization: Bearer fmk_live_…` |

## OAuth

不带凭证也能连上 MCP 地址，并使用免费的 `find` 和 `describe`；调用 `call` 或 `account` 时返回 401 和 `WWW-Authenticate: Bearer resource_metadata="https://api.feedmcp.com/.well-known/oauth-protected-resource/mcp"`，客户端据此找到授权服务器（`https://api.feedmcp.com/.well-known/oauth-authorization-server`），自动注册（`POST /oauth/register`）、打开授权页、用授权码加 PKCE（S256）换访问令牌。访问令牌以 `fmo_` 开头，1 小时有效，到期用刷新令牌自动续；它在 MCP 和 `/v1` 接口上和 API Key 一样计费。每次授权在[控制台的 API Key 页](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)显示为一条「OAuth 授权」，吊销后立即失效。给 AI 看的完整说明：[auth.md](https://feedmcp.com/auth.md)。

**连上了却没有提示登录？** 有些客户端只在连接被拒绝时才显示登录按钮。把地址换成 `https://api.feedmcp.com/mcp/login`，它一连接就要求登录，其他用法完全一样，API Key 也能用。

## API Key

每个请求在请求头里带上 API Key：

```http
Authorization: Bearer fmk_live_…
```

## 要点

- Key 以 `fmk_live_` 开头，只在创建时显示一次。
- **不要把 Key 放在网址里**，也不要写进前端代码或提交到代码仓库。
- 一个账户最多 10 把 Key（OAuth 授权不占名额），可以随时吊销。
- 每把 Key 可以设**花费上限**，花到上限后调用返回 `key_spend_cap_reached`。给 AI、脚本、同事各建一把，互不影响。
- 查目录、价格、状态不需要 Key。

## 不需要 Key 的接口

| 地址 | 内容 |
| --- | --- |
| `GET https://api.feedmcp.com/v1/catalog` | 全部接口、参数和价格 |
| `GET https://api.feedmcp.com/v1/catalog/prices` | 价格表 |
| `GET https://api.feedmcp.com/v1/catalog/search?q=…` | 按自然语言找接口 |
| `GET https://api.feedmcp.com/v1/catalog/status` | 各平台状态 |

---

网页版: https://feedmcp.com/zh/docs/authentication/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs
