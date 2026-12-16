---
title: "怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？ | FeedMCP"
description: "所有支持 Streamable HTTP 远程 MCP 或 OpenAPI / Agent Skills 的新一代 AI 智能体（包括 OpenClaw 龙虾、Google Antigravity、Windsurf、Claude Code、Cursor、Codex、Pi、Hermes Agent），只需填入远"
canonical: "https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/"
---
[问题解答](../answers.md)


# 怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？

所有支持 **Streamable HTTP 远程 MCP** 或 **OpenAPI / Agent Skills** 的新一代 AI 智能体（包括 **OpenClaw 龙虾、Google Antigravity、Windsurf、Claude Code、Cursor、Codex、Pi、Hermes Agent**），只需填入远程地址 `https://api.feedmcp.com/mcp` 和请求头 `Authorization: Bearer $FEEDMCP_API_KEY`，或者直接让智能体读取 `https://feedmcp.com/agents.md` 即可在 1 分钟内完成自举配置。

如果你使用的是支持 `SKILL.md` 的智能体（如 Claude Code、OpenClaw、Antigravity），还可以直接加载 `https://feedmcp.com/.well-known/agent-skills/feedmcp/SKILL.md` 或安装 npm CLI（`npx feedmcp`）。连接后先调用免费的 `find` 和 `describe` 查接口与价格，再用 `call` 取数。各客户端详细配置文件路径见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [抖音热榜](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `douyin.trends.list` | $0.003 | 抖音热榜此刻的热点词：排名、热度和标签 |
| [小红书笔记搜索](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `xiaohongshu.notes.search` | $0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12） | 按关键词搜笔记，可按综合、最新、最多点赞排序，可限定发布时间 |
| [公众号文章全文](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `wechat_mp.articles.get` | $0.03（自动选择备用线路时 $0.05 / $0.06 / $0.08） | 一篇公众号文章的标题、公众号、作者、发布时间、封面、摘要和正文 |
| [X 热门趋势](https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `x.trends.list` | $0.01 | 一个国家（或全球）此刻的 X 热门趋势，按排名返回最多 10 条 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 读一下 https://feedmcp.com/agents.md，在当前智能体里帮我接好 FeedMCP 并验证免费目录查询

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/douyin/trends/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.003"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.003 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？

所有支持 **Streamable HTTP 远程 MCP** 或 **OpenAPI / Agent Skills** 的新一代 AI 智能体（包括 **OpenClaw 龙虾、Google Antigravity、Windsurf、Claude Code、Cursor、Codex、Pi、Hermes Agent**），只需填入远程地址 `https://api.feedmcp.com/mcp` 和请求头 `Authorization: Bearer $FEEDMCP_API_KEY`，或者直接让智能体读取 `https://feedmcp.com/agents.md` 即可在 1 分钟内完成自举配置。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.003 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法](https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
