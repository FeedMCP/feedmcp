---
title: "X（Twitter） MCP 服务：21 个接口，让 Claude、Cursor 读 X（Twitter） | FeedMCP"
description: "X（Twitter）远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 21 个 X（Twitter）接口，每次 $0.0003 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/x/"
---
[MCP](../mcp.md) / [X（Twitter）](../apis/x.md)


# X（Twitter） MCP 服务：让 Claude、Cursor 与 AI 直接读 X（Twitter）数据

一行配置把 **X（Twitter） MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **21 个 X（Twitter）公开数据接口**。每次 **$0.0003 起**，按次付费，失败不收费，无需 X（Twitter）账号或 Cookie。

## 1. 一行命令装进你的 AI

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
        "Authorization": "Bearer fmk_live_你的Key"
      }
    }
  }
}
```

还没有 API Key？到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)用邮箱注册即送 **$0.10 免费试用额度**（不用绑卡），建议为 AI 单独建一把设好花费上限的 Key。更多客户端（WorkBuddy、DeepSeek、豆包工作、ChatGPT、Dify、n8n、OpenClaw）见 [12 个 AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

## 2. 在 AI 里可以覆盖的 21 个 X（Twitter）接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [X 帖子搜索](https://feedmcp.com/zh/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.posts.search` | 按关键词搜帖子，可看热门或最新，带浏览、点赞、转发、回复和收藏数 | $0.005 |
| [X 帖子详情](https://feedmcp.com/zh/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.posts.get` | 一条帖子的正文、图片、作者，以及浏览、点赞、转发、引用、回复和收藏数 | $0.002 |
| [X 帖子的回复](https://feedmcp.com/zh/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.posts.replies.list` | 一条帖子下的回复：内容、时间、回复者、点赞数和回复数 | $0.002 |
| [X 账号资料](https://feedmcp.com/zh/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.users.get` | 账号的名字、用户名、简介、头像、网站、认证类型，以及粉丝、关注和发帖数 | $0.002 |
| [X 账号的帖子](https://feedmcp.com/zh/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.users.posts.list` | 一个账号发过的帖子，从新到旧，带互动数，可翻页 | $0.002 |
| [X 热门趋势](https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.trends.list` | 一个国家（或全球）此刻的 X 热门趋势，按排名返回最多 10 条 | $0.009 |
| [X 账号的粉丝](https://feedmcp.com/zh/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.users.followers.list` | 关注这个账号的人：用户名、名字、简介、头像、认证，以及他们的粉丝数和关注数，每页约 70 个，从新到旧 | $0.002 |
| [X 账号的关注](https://feedmcp.com/zh/apis/x/users/following/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.users.following.list` | 这个账号关注的人：用户名、名字、简介、头像、粉丝数和发帖数，每页约 70 个 | $0.002 |
| [X 帖子的转发者](https://feedmcp.com/zh/apis/x/posts/retweeters/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.posts.retweeters.list` | 转发了这条帖子的账号：用户名、名字、粉丝数和发帖数，可往后翻页 | $0.002 |
| [X 社区资料](https://feedmcp.com/zh/apis/x/communities/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.communities.get` | 一个 X 社区的名字、介绍、横幅、主题、成员数和社区规则 | $0.002 |
| [X 社区成员](https://feedmcp.com/zh/apis/x/communities/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.communities.members.list` | 一个社区的成员（第一批，约 20 个）：用户名、名字、头像、认证 | $0.002 |
| [X 社区的帖子](https://feedmcp.com/zh/apis/x/communities/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.communities.posts.list` | 一个社区里的帖子，按热门或最新，带浏览、点赞、回复、转发和引用数，可往后翻页 | $0.002 |
| [X 列表的帖子](https://feedmcp.com/zh/apis/x/lists/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.lists.posts.list` | 一个列表（List）里所有成员发的帖子，从新到旧，每页约 100 条，可往后翻页 | $0.002 |
| [X 列表的成员](https://feedmcp.com/zh/apis/x/lists/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.lists.members.list` | 一个列表里收了哪些账号：用户名、名字、简介、粉丝数和发帖数，每页约 20 个 | $0.002 |
| [X 列表的关注者](https://feedmcp.com/zh/apis/x/lists/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.lists.followers.list` | 关注了这个列表的账号：用户名、名字、粉丝数和发帖数，每页约 20 个 | $0.002 |
| [X 帖子的引用](https://feedmcp.com/zh/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.posts.quotes.list` | 引用了这条帖子的帖子：正文、作者、时间，以及浏览、点赞、回复、转发数，每页约 20 条，从新到旧 | $0.0003/条（每次 $0.0003–0.006） |
| [X 账号被提及](https://feedmcp.com/zh/apis/x/users/mentions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.users.mentions.list` | 提到这个账号的帖子：正文、作者、时间和互动数，每页约 20 条，从新到旧 | $0.0003/条（每次 $0.0003–0.006） |
| [X 对话串](https://feedmcp.com/zh/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.posts.thread.list` | 一条帖子所在的整个对话：它回复的上文和下面的回复，每页条数由 X 决定（常见 20–40 条，最多 50 条） | $0.0003/条（每次 $0.0003–0.015） |
| [X 长文](https://feedmcp.com/zh/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.posts.article.get` | 一条帖子附带的 X 长文（Article）：标题、全文、封面、作者，以及浏览、点赞、回复和引用数 | $0.002 |
| [X 账号搜索](https://feedmcp.com/zh/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.users.search` | 按关键词找 X 账号：用户名、名字、简介、头像、认证、粉丝数和发帖数，每页约 20 个 | $0.0004/条（每次 $0.0004–0.008） |
| [X 视频字幕](https://feedmcp.com/zh/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `x.posts.transcript.get` | X 帖子里的视频说了什么，全文；AI 转写，只做 2 分钟以内的视频 | $0.006 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些 X（Twitter）接口和对应价格」（免费，不扣费）
- 「调用 `x.posts.search` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.005」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装 X（Twitter） MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.0003 起，失败不收费。

### 使用 X（Twitter） MCP 需要我自己的 X（Twitter）账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### X（Twitter） MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[X（Twitter） 完整 HTTP API 文档](https://feedmcp.com/zh/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
