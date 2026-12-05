# FeedMCP for DeepSeek Harness (`@feedmcp/dsh`)

中文 | [English](README.en.md)

在 **DeepSeek Harness (DSH)** 里一键读取 **21 个国内外社交媒体、达人营销、广告库与电商平台（193 个接口）** 的实时公开数据：小红书（含蒲公英）、抖音（含星图与巨量算数）、微信公众号、视频号、微信搜一搜/指数、微博、知乎、B 站、快手，以及 TikTok（含广告库与 TikTok Shop）、YouTube、Instagram、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Meta/Google 广告库与 7 平台视频字幕。

**免部署、免账号/Cookie、无封号风险、纯按次付费（$0.0003 起，失败/超时/404 全部免费）。**

> **说明**：FeedMCP（[`feedmcp.com`](https://feedmcp.com/zh/?utm_source=dsh_plugin)）是托管式**社媒数据 MCP 与统一 HTTP API**，与用于解析 RSS 订阅源的开源 `feed-mcp` 无关。

## 插件包含什么

1. **自动接入 FeedMCP 远程 MCP**（`https://api.feedmcp.com/mcp`，基于 DSH 官方 `@deepseek-ai/dsh-mcp-client`）：只向模型注册 4 个精简工具（`mcp__feedmcp__find`、`describe`、`call`、`account`），不撑爆上下文 Token。
2. **附带 `feedmcp-data` 技能**：自动遵循「先免费查接口和报价 → 再带 `max_price` 限价调用 → 幂等防重扣 → 注明来源」的最佳实践。

## 安装

```sh
dsh plugin --profile desktop add @feedmcp/dsh
```

*(若你使用 `web` 或 `tui` Profile，把 `desktop` 替换成对应的 Profile 名即可；也可直接在 DSH 插件市场搜索 `@feedmcp/dsh` 或 `feedmcp` 一键安装。)*

## 配置 API Key

`find`（搜接口）和 `describe`（看参数与价格）**无需 Key、完全免费**。实际调用 `call` 拉取数据时：

1. 前往 **[FeedMCP 控制台](https://feedmcp.com/zh/console/keys/?utm_source=dsh_plugin)** 用邮箱验证码登录，新用户即送 **$0.10 免费试用额度**（无需绑卡，余额永不过期）；
2. 建一把专门给 DSH 使用的 API Key（建议设置单 Key 花费上限）；
3. 启动 DSH 前在环境变量中设置 `FEEDMCP_API_KEY`（不会写入配置文件，也不会拼进 URL）：

```sh
export FEEDMCP_API_KEY="<your-feedmcp-api-key>"
```

修改环境变量后重启 DeepSeek Harness 即可生效。

## 可以直接对 DSH 这样说

- 「帮我搜一下小红书上关于『家用咖啡机』的热门笔记，并抓取前 2 篇的评论总结用户痛点」
- 「拉取今天抖音、微博、B 站和 X 的实时热搜榜前 10，整理一份热点选题简报」
- 「查一下这个抖音达人在星图上的报价、粉丝画像和近 30 天作品数据」
- 「查一下这个微信公众号最近 10 篇文章的标题、阅读数和点赞情况」

## 本地验证

```sh
npm test
```

校验 `dsh.bundle` 声明、`cordis.patch.yml`、`SKILL.md` Frontmatter，并无 Key 实测连接 `https://api.feedmcp.com/mcp`（验证列出 4 个工具并调用免费 `find`，零费用）。

## 相关链接

- 免费领 Key（送 $0.10）：https://feedmcp.com/zh/console/keys/?utm_source=dsh_plugin
- 接口列表与定价：https://feedmcp.com/zh/pricing/?utm_source=dsh_plugin
- AI 文档索引：https://feedmcp.com/zh/llms.txt
- 问题反馈：https://github.com/FeedMCP/feedmcp/issues 或 support@feedmcp.com

MIT License.
