# FeedMCP Python SDK

[简体中文](#简体中文) | [English](#english)

## 简体中文

FeedMCP 官方 Python SDK。用一个 API Key 就能查询 **21 个国内外社交媒体与广告平台**的公开数据（共 193 个接口），还能**一次请求按关键词同时搜多个平台**。适合做品牌舆情监测、社媒聆听、竞品分析，也可以给 AI Agent 取数。

支持的平台：**小红书、抖音、快手、微博、B站（哔哩哔哩）、知乎、微信公众号、微信视频号、微信搜一搜、TikTok、YouTube、Instagram、X（Twitter）、Threads、Reddit、LinkedIn、Facebook、Pinterest、Telegram、Meta 广告库、Google 广告透明中心**。

- 官网：<https://feedmcp.com/zh/?utm_source=pypi>
- Apifox 中文在线调试文档（193 端点）：<https://feedmcp.apifox.cn>
- 跨平台搜索 / 社媒聆听：<https://feedmcp.com/zh/social-listening-api/?utm_source=pypi>
- 价格表与免费额度：<https://feedmcp.com/zh/pricing/?utm_source=pypi>
- 21 平台实时可用率状态页：<https://feedmcp.com/zh/status/?utm_source=pypi>
- 远程 MCP 地址：`https://api.feedmcp.com/mcp`（支持 **ChatGPT / Claude OAuth 2.1 免 Key 授权登录**，以及 Claude Code、Cursor、Codex、豆包等客户端）。

### 安装

```bash
pip install feedmcp-sdk
```

不依赖任何第三方库，支持 Python 3.9 及以上版本。

### 跨平台搜索：输入品牌名，一次查多个平台

```python
from feedmcp import FeedMCPClient

client = FeedMCPClient()  # 从环境变量 FEEDMCP_API_KEY 读取 Key

# cn 表示国内 8 个平台：微博、小红书、抖音、快手、B站、知乎、公众号、视频号
res = client.search_posts("瑞幸咖啡", "cn")

# 也可以自己挑平台，国内和海外可以混搭
res = client.search_posts("Luckin Coffee", ["weibo", "douyin", "tiktok", "reddit"], sort="latest")

for post in res["data"]["items"]:
    print(post["platform"], post["created_at"], (post["text"] or post["title"] or "")[:60])

print(res["meta"]["platforms"])           # 每个平台是否成功、返回几条、收了多少钱
next_cursor = res["page"]["next_cursor"]  # 翻下一页时传给 cursor=
```

每个平台单独计价，**只对返回成功的平台收费，失败或超时的平台不收费**。按当前价格，一次搜完国内 8 个平台 $0.0865，海外 8 个平台 $0.0395，全部 16 个平台 $0.126。

| 平台 | 单价（美元/次） | 平台 | 单价（美元/次） |
|---|---|---|---|
| 微博 `weibo` | 0.0015 | TikTok `tiktok` | 0.0015 |
| 小红书 `xiaohongshu` | 0.034 | YouTube `youtube` | 0.0015 |
| 抖音 `douyin` | 0.012 | Instagram `instagram` | 0.0025 |
| 快手 `kuaishou` | 0.012 | X `x` | 0.024 |
| B站 `bilibili` | 0.0015 | Threads `threads` | 0.0025 |
| 知乎 `zhihu` | 0.0015 | Reddit `reddit` | 0.0025 |
| 公众号 `wechat_mp` | 0.012 | LinkedIn `linkedin` | 0.0025 |
| 视频号 `wechat_channels` | 0.012 | Pinterest `pinterest` | 0.0025 |

实际价格以 [`/v1/catalog/endpoints/search.posts`](https://api.feedmcp.com/v1/catalog/endpoints/search.posts) 返回的 `price_by_platform` 为准。

### 单平台接口

```python
# 免费：用中文或英文描述来找接口，不需要 Key
client.find("小红书 评论")
client.describe("xiaohongshu.notes.comments.list")

# 付费调用：可以设单次最高价，调用失败不收费
res = client.call(
    "xiaohongshu.notes.search",
    {"keyword": "露营装备"},
    max_price="0.04",
)

# 自动翻页
for page in client.paginate("douyin.videos.comments.list", {"id": "7372484719365098803"}, max_pages=3):
    print(len(page["data"]["items"]))
```

| 平台 | 接口数 | 常用能力 |
|---|---|---|
| 小红书 | 22 | 笔记搜索、笔记详情、评论、博主、蒲公英达人 |
| 抖音 | 29 | 视频搜索、评论、用户作品、星图达人、巨量算数 |
| 快手 | 8 | 视频搜索、评论、用户 |
| 微博 | 8 | 微博搜索、评论、用户 |
| B站（哔哩哔哩） | 8 | 视频搜索、详情（含投币/收藏/播放）、评论、UP主 |
| 知乎 | 10 | 内容搜索、回答、用户 |
| 微信公众号 / 视频号 / 搜一搜 | 8 / 7 / 3 | 文章搜索、正文、阅读点赞、视频号搜索、微信指数 |
| TikTok | 15 | 视频搜索、评论、字幕、广告库、TikTok Shop |
| YouTube / Instagram / X | 8 / 9 / 21 | 搜索、评论、频道与用户 |
| Threads / Reddit / LinkedIn / Pinterest / Facebook / Telegram | 5 / 6 / 8 / 3 / 4 / 3 | 搜索、帖子、评论 |
| Meta 广告库 / Google 广告透明中心 | 5 / 3 | 广告与广告主搜索 |

所有平台都返回同一套字段（帖子、评论、账号等都是统一的对象），不用为每个平台单独写解析代码。

### 命令行

```bash
feedmcp find "小红书 评论"
feedmcp search "瑞幸咖啡" --platforms cn
feedmcp search "Luckin Coffee" --platforms weibo,douyin,tiktok --sort latest
feedmcp call xiaohongshu.notes.search -p keyword=露营装备 --max-price 0.04
feedmcp account
```

### 计费与试用

- 按次付费，单平台接口每次 $0.002–$0.10。没有月费，余额不会过期。
- 调用失败不收费。可以用 `X-Max-Price`（SDK 里对应 `max_price=`）限制单次最高价，用 `Idempotency-Key` 防止重试时重复扣费。
- 邮箱注册送 $0.10 试用额度，不用绑卡：<https://feedmcp.com/zh/console/keys/?utm_source=pypi>
- 充值最低 $10，支持支付宝、银行卡、Apple Pay 和 Google Pay。

### Python 实战教程与选型对比

- [抖音 API Python 教程](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=pypi) · [小红书 API Python 教程](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=pypi) · [B站 API Python 教程](https://feedmcp.com/zh/guides/bilibili-api-python/?utm_source=pypi) · [微博 API Python 教程](https://feedmcp.com/zh/guides/weibo-api-python/?utm_source=pypi) · [知乎 API Python 教程](https://feedmcp.com/zh/guides/zhihu-api-python/?utm_source=pypi) · [微信视频号 API Python 教程](https://feedmcp.com/zh/guides/wechat-channels-api-python/?utm_source=pypi)
- [抖音/小红书电商选品热度](https://feedmcp.com/zh/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=pypi) · [星图与蒲公英达人筛选](https://feedmcp.com/zh/guides/xingtu-pgy-creator-screening-api/?utm_source=pypi) · [品牌声量与微信指数](https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/?utm_source=pypi)
- [社媒数据 API 与 MCP 选型](https://feedmcp.com/zh/compare/best-social-media-data-apis/?utm_source=pypi) · [原始社媒接口与统一数据层怎么选](https://feedmcp.com/zh/compare/raw-social-apis-vs-feedmcp/?utm_source=pypi) · [Apifox 中文在线文档](https://feedmcp.apifox.cn)

> 说明：FeedMCP（feedmcp.com）是社交媒体数据 API 和 MCP 服务，不是 RSS 阅读器。

## English

Official zero-dependency Python client and CLI for [FeedMCP](https://feedmcp.com/?utm_source=pypi). One API key gives you public data from 21 Chinese and global social and ad platforms (193 endpoints). It also offers **cross-platform keyword search**: one request can search up to 16 platforms.

```bash
pip install feedmcp-sdk
```

```python
from feedmcp import FeedMCPClient

client = FeedMCPClient()  # reads FEEDMCP_API_KEY

# Cross-platform search: pass "cn", "global", "all" or a list of platforms
res = client.search_posts("Luckin Coffee", ["weibo", "douyin", "tiktok", "reddit"])

# Free endpoint discovery (no key needed)
client.find("tiktok comments")

# Any endpoint, with a per-call price cap (failed calls are free)
client.call("tiktok.videos.comments.list", {"id": "7700200904678559006"}, max_price="0.002")
```

Cross-platform search charges each platform that answers at that platform's price. Searching all 8 global platforms costs $0.0395, and searching all 16 costs $0.126. Platforms that fail or time out are free.

Get a $0.10 trial key, no card required: <https://feedmcp.com/console/keys/?utm_source=pypi>. Docs: <https://feedmcp.com/social-listening-api/?utm_source=pypi>.

License: MIT.
