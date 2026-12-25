# feedmcp：小红书、抖音、公众号等 21 个平台的数据 API（JS/TS SDK 和命令行）

[简体中文](#简体中文) | [English](#english)

## 简体中文

[FeedMCP](https://feedmcp.com/zh/?utm_source=npm) 的官方 Node.js / TypeScript SDK 和命令行，零依赖。一把 API Key 查 21 个平台、194 个接口的公开数据，返回统一的 JSON，不用登录平台账号，也不用准备 Cookie。

| 平台 | 能查什么 |
|---|---|
| [小红书](https://feedmcp.com/zh/apis/xiaohongshu/) | 按关键词搜笔记，笔记详情和点赞、收藏、评论数，评论和回复，博主资料和笔记，蒲公英博主报价和粉丝画像，关键词每日指数 |
| [抖音](https://feedmcp.com/zh/apis/douyin/) | 按关键词搜视频，作品的点赞、评论、收藏、分享数，评论和回复，账号作品，热榜，星图达人报价，巨量算数关键词指数 |
| [微信公众号](https://feedmcp.com/zh/apis/wechat_mp/) | 按关键词搜文章，文章全文，阅读数和互动数，留言，历史文章，账号资料 |
| [视频号](https://feedmcp.com/zh/apis/wechat_channels/) | 按关键词搜视频，账号作品，每条的点赞、收藏、转发、评论数，评论 |
| [微信指数、搜一搜](https://feedmcp.com/zh/apis/wechat/) | 关键词最近 30 天的每日指数，联想词，账号搜索 |
| [微博](https://feedmcp.com/zh/apis/weibo/) | 按关键词实时搜索，评论和回复，热搜榜，用户微博 |
| [B站](https://feedmcp.com/zh/apis/bilibili/) | 按关键词搜视频，播放、点赞、投币、收藏数，评论，UP 主作品，热搜 |
| [知乎](https://feedmcp.com/zh/apis/zhihu/) | 按关键词搜回答和文章，问题下的回答，回答全文，评论，热榜 |
| [快手](https://feedmcp.com/zh/apis/kuaishou/) | 按关键词搜作品，播放、点赞、评论数，评论，账号作品，热榜 |

另有 TikTok（含广告库和 TikTok Shop）、YouTube、Instagram、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Meta 广告库、Google 广告透明中心。

- **价格**：按次付费，每次 $0.003 起，没有月费，失败不收费。
- **试用**：注册送 $0.10，不用绑卡：[领取 API Key](https://feedmcp.com/console/keys/?utm_source=npm)
- **防超支**：每次调用可以设最高价，每把 Key 可以设总花费上限。
- **也可以用 MCP**：[`@feedmcp/mcp`](https://www.npmjs.com/package/@feedmcp/mcp)，接 Claude、Cursor、Cherry Studio 等客户端。

```bash
npm install feedmcp
```

```js
import { FeedMCPClient } from "feedmcp";

const client = new FeedMCPClient(); // 读取环境变量 FEEDMCP_API_KEY

// 按关键词搜抖音视频
const videos = await client.call("douyin.videos.search", { keyword: "露营帐篷" }, { maxPrice: "0.03" });

// 读第一条视频的评论
const comments = await client.call(
  "douyin.videos.comments.list",
  { id: videos.data.items[0].id },
  { maxPrice: "0.003" },
);
console.log(comments.data.items);
```

不写代码，也可以直接用命令行（查接口和报价免费）：

```bash
npx feedmcp find "小红书评论"
npx feedmcp describe xiaohongshu.notes.comments.list
```

更多：[全部接口和价格](https://feedmcp.com/zh/pricing/?utm_source=npm) · [中文文档](https://feedmcp.com/zh/docs/?utm_source=npm) · [运行状态](https://feedmcp.com/zh/status/?utm_source=npm)

## English

Official zero-dependency Node.js/TypeScript client and CLI for [FeedMCP](https://feedmcp.com/?utm_source=npm) — unified public social media, creator marketing, ad library, and e-commerce data across 21 global and Chinese platforms (194 endpoints).

> Note: FeedMCP (`feedmcp.com`) is a social media data MCP server and HTTP API, not an RSS feed reader.

### Install

```bash
npm install feedmcp
# or run the CLI directly without installing:
npx feedmcp find "tiktok comments"
```

### Quick Start

```js
import { FeedMCPClient } from "feedmcp";

const client = new FeedMCPClient(); // reads process.env.FEEDMCP_API_KEY

// 1. Free discovery (no API key required)
const matches = await client.find("tiktok comments");
const spec = await client.describe("tiktok.videos.comments.list");

// 2. Paid call with per-call spend cap (failed calls are free)
const res = await client.call(
  "tiktok.videos.comments.list",
  { id: "7700200904678559006" },
  { maxPrice: "0.003" },
);
console.log(res.data.items, res.meta.billing);

// 3. Auto-paginate
for await (const page of client.paginate("douyin.videos.comments.list", { id: "7372484719365098803" }, { maxPages: 3, maxPrice: "0.003" })) {
  console.log(page.data.items.length);
}
```

### CLI

```bash
npx feedmcp find "xiaohongshu comments"
npx feedmcp describe douyin.trends.list
npx feedmcp prices --platform tiktok
npx feedmcp status
npx feedmcp call douyin.trends.list --max-price 0.003
npx feedmcp account
```

Get a free `$0.10` trial API key (no card required): https://feedmcp.com/console/keys/?utm_source=npm
