---
title: "Chinese AI Clients for FeedMCP: Doubao Work, QwenWork, Coze, Trae, CodeBuddy, Lingma & Dify | FeedMCP"
description: "How to connect the FeedMCP remote MCP server in Doubao Work, QwenWork, Coze, Trae, CodeBuddy, Lingma, Cherry Studio and Dify: methods, setup paths and auth."
canonical: "https://feedmcp.com/integrations/china-ai-clients/"
---
[Integrations](../integrations.md) / Chinese AI clients compatibility list


# Chinese AI clients that work with FeedMCP: compatibility list

Doubao Work, QwenWork, Coze, Trae, CodeBuddy, WorkBuddy, Cherry Studio, Dify and Lingma can all connect to the FeedMCP remote MCP server (`https://api.feedmcp.com/mcp`) and read public data from Xiaohongshu, Douyin, WeChat, Bilibili, Zhihu, Weibo and the rest of 21 platforms. Setup paths below were checked against each vendor's official docs (December 2026).

| Client | Method | Sign-in | Where to set it up | Instructions |
| --- | --- | --- | --- | --- |
| Doubao Work | Custom connector (HTTP) | OAuth, no key | Plugins or Connectors → Add → New custom connector | [Full guide](https://feedmcp.com/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) |
| QwenWork | Connector (Streamable HTTP) | API key (header) | Extensions → Connectors → + Add | [See below](#qwenwork) |
| Coze China (now TRAE Lite) | MCP plugin, or env variable + REST API | API key (header list) | Resource library → + Resource → Plugin | [Full guide](https://feedmcp.com/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) |
| Trae | Remote MCP | API key (header) | Settings → MCP → Add → Add manually | [See below](#trae) |
| CodeBuddy IDE (WorkBuddy Code) | Remote MCP (streamableHttp) | API key (header) | `~/.codebuddy/mcp.json` | [See below](#codebuddy-ide-workbuddy-code) |
| WorkBuddy | Remote MCP (Streamable HTTP) | API key (header) | MCP / tool settings → Custom remote MCP | [Full guide](https://feedmcp.com/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) |
| Cherry Studio | Remote MCP (Streamable HTTP) | API key (header) | Settings → MCP Servers → Add Server | [Full guide](https://feedmcp.com/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) |
| Dify | MCP tool (HTTP) | OAuth, or API key (custom header) | Integrations → Tools → MCP | [See below](#dify) |
| Lingma (Qoder CN) | STDIO via mcp-remote | API Key | Personal settings → MCP services → + | [See below](#lingma-qoder-cn) |
| Qwen (Qwen-Agent / Model Studio) | Remote MCP, or OpenAPI import in Model Studio | API Key | Qwen-Agent config / Model Studio custom tool | [Full guide](https://feedmcp.com/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) |
| DeepSeek | Through Cherry Studio and similar clients, or API function calling | API Key | Enable the DeepSeek model and FeedMCP in the client | [Full guide](https://feedmcp.com/integrations/deepseek/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) |

## Generic settings

Any client that can add a Streamable HTTP remote MCP server takes these values:

| Field | Value |
| --- | --- |
| Server name | `feedmcp` |
| Transport | Streamable HTTP (config files may spell it `streamable-http` or `streamableHttp`) |
| Server URL | `https://api.feedmcp.com/mcp` |
| Header | `Authorization: Bearer fmk_live_YOUR_KEY` |

Create a key in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations). Email sign-up includes $0.10 trial credit with no card. Give each client its own key with a spend cap.

## Trae

Go to **Settings → MCP → Add → Add manually**, paste this JSON and confirm. To use it in one project only, turn on project-level MCP under **Settings → MCP**, put the JSON in `.trae/mcp.json` at the project root, and add that file to `.gitignore`.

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

Official docs: [Trae: add MCP servers](https://docs.trae.cn/ide_add-mcp-servers)

## CodeBuddy IDE (WorkBuddy Code)

Open the **MCP** page from the gear icon at the top right of the chat panel, or choose **+ → MCP → Configure MCP** at the bottom left of the input box, and edit the user-level `~/.codebuddy/mcp.json` (`%USERPROFILE%\.codebuddy\mcp.json` on Windows):

```json
{
  "mcpServers": {
    "feedmcp": {
      "type": "streamableHttp",
      "url": "https://api.feedmcp.com/mcp",
      "headers": {
        "Authorization": "Bearer fmk_live_YOUR_KEY"
      }
    }
  }
}
```

Values in `headers` are not expanded from environment variables, so write the key itself. Save, then check the connection under My MCP. Official docs: [CodeBuddy MCP](https://www.codebuddy.cn/docs/ide/User-guide/MCP)

## QwenWork

Go to **Extensions → Connectors** in the left sidebar and choose **+ Add** at the top right:

- **Paste JSON config**: paste the JSON below and choose Import.
- **Fill in manually**: choose Streamable HTTP as the server type, enter `https://api.feedmcp.com/mcp` as the server address, and add the header `Authorization: Bearer fmk_live_YOUR_KEY`.

```json
{
  "mcpServers": {
    "feedmcp": {
      "type": "streamable-http",
      "url": "https://api.feedmcp.com/mcp",
      "headers": {
        "Authorization": "Bearer fmk_live_YOUR_KEY"
      }
    }
  }
}
```

Start a **new task** after adding it; existing chats don't pick up new connectors. Official docs: [QwenWork connectors](https://help.aliyun.com/zh/qwenwork/qw-connectors)

## Dify

Go to **Integrations → Tools → MCP** and add an MCP server: enter `https://api.feedmcp.com/mcp` as the server URL, plus a name and a server identifier (such as `feedmcp`). Choose one way to authenticate:

- **OAuth, no key**: keep dynamic client registration on, follow the authorization prompt, sign in to FeedMCP with an email code and click Allow.
- **API key**: under advanced options, add the custom header `Authorization: Bearer fmk_live_YOUR_KEY`.

Then pick FeedMCP tools in a workflow Tool node or Agent node. For HTTP Request nodes or OpenAPI import, see the [Dify & n8n guide](https://feedmcp.com/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations). Official docs: [Dify: connect MCP servers](https://docs.dify.ai/en/cloud/use-dify/workspace/tools)

## Lingma (Qoder CN)

The Lingma plugin offers STDIO and SSE MCP servers. FeedMCP uses Streamable HTTP, so add it as STDIO through `mcp-remote` (Node.js required): open **Personal settings → MCP services** from your avatar at the top right, choose **+**, and add this JSON through the config file. MCP tools work in **agent mode**.

```json
{
  "mcpServers": {
    "feedmcp": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://api.feedmcp.com/mcp",
        "--header",
        "Authorization: Bearer fmk_live_YOUR_KEY"
      ]
    }
  }
}
```

Official docs: [Lingma MCP](https://help.aliyun.com/zh/lingma/guide-for-using-mcp)

## Check the connection

Start a new chat and ask "Use the FeedMCP find tool to look up the Douyin trending endpoint". If it returns `douyin.trends.list` at $0.003, you are connected. This check is free.

## Mainland China network

FeedMCP uses standard HTTPS (port 443) and fetches platform data in the cloud, so you need no local scraper, social media account or proxy pool. Check the network first with this free command (no key):

```bash
curl -i https://api.feedmcp.com/v1/catalog/status
```

## Questions

### Which Chinese clients can connect to FeedMCP without an API key?

Doubao Work custom connectors and Dify MCP tools support OAuth: enter the address, sign in to FeedMCP in your browser and click Allow, with no key to copy. Other clients send `Authorization: Bearer fmk_live_…` as a header.

### What if a client only accepts STDIO MCP servers?

Bridge it with `mcp-remote`, which turns the remote address into a local process, as in the [Lingma (Qoder CN)](#lingma-qoder-cn) setup above. Node.js must be installed.

### Can Coze China still connect to FeedMCP?

Yes. Accounts with the Resource library create a plugin from the MCP server. In TRAE Lite coding, store the key as an environment variable and let the AI call the REST API. See the [Coze guide](https://feedmcp.com/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations).

### How much does FeedMCP cost in these clients?

Pay per call with no subscription, from $0.0005 (most platforms $0.003/call; Xiaohongshu and WeChat $0.03/call). Failed calls are free. Email sign-up includes $0.10 trial credit; top-ups start at $10 with Alipay supported.

## More ways to connect

- [All client guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)
- [Postman / Apifox OpenAPI import](https://feedmcp.com/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations): try calls in an API client before writing code

---

HTML version: https://feedmcp.com/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations
