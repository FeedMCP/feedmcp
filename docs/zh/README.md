# FeedMCP 中文完整文档索引（21 平台 · 311 接口）

> 本目录由 [FeedMCP 官网](https://feedmcp.com/zh/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-index) 每日自动镜像同步（GitHub 仓库保留中英双语核心文档，其余 12 种语言请直接访问官网对应语种版本）。
>
> **官网**：[English](https://feedmcp.com/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-index) · [简体中文](https://feedmcp.com/zh/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-index) · [繁體中文](https://feedmcp.com/zh-hant/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-index)
>
> **远程 MCP 地址**：`https://api.feedmcp.com/mcp`（Streamable HTTP，`find` / `describe` 免费免 Key）
> **免费试用**：前往 [FeedMCP 控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-index) 用邮箱注册即送 **$0.10**（免绑卡） · [完整定价表](./pricing.md) · [English Docs](../README.md)

## 核心入口

- [定价与免费试用](./pricing.md) · [数据接口总览](./apis.md) · [远程 MCP 总览](./mcp.md) · [AI 客户端接入总览](./integrations.md)
- [中文 llms.txt](./llms.txt) · [Agent 自动接入说明 (`agents.md`)](../agents.md) · [OpenAPI 规范](../openapi.json) · [实时价格 JSON](../prices.json)

## 1. 21 个平台 MCP 服务指南

- [Ahrefs MCP 服务：4 个接口，让 Claude、Cursor 查 DR 和外链](./mcp/ahrefs.md)
- [AI 回答 MCP 服务：14 个接口，去问豆包、DeepSeek 和 ChatGPT](./mcp/ai_answers.md)
- [阿里国际站 MCP 服务：2 个接口，让 Claude、Cursor 读阿里国际站](./mcp/alibaba.md)
- [1688 MCP 服务：9 个接口，让 Claude、Cursor 读1688](./mcp/alibaba1688.md)
- [速卖通 MCP 服务：3 个接口，让 Claude、Cursor 读速卖通](./mcp/aliexpress.md)
- [亚马逊 MCP 服务：9 个接口，让 Claude、Cursor 读亚马逊](./mcp/amazon.md)
- [B 站 MCP 服务：8 个接口，让 Claude、Cursor 读 B 站](./mcp/bilibili.md)
- [得物 MCP 服务：3 个接口，让 Claude、Cursor 读得物](./mcp/dewu.md)
- [抖音 MCP 服务：31 个接口，让 Claude、Cursor 读抖音](./mcp/douyin.md)
- [eBay MCP 服务：3 个接口，让 Claude、Cursor 读 eBay](./mcp/ebay.md)
- [Etsy MCP 服务：3 个接口，让 Claude、Cursor 读 Etsy](./mcp/etsy.md)
- [Facebook MCP 服务：7 个接口，让 Claude、Cursor 读 Facebook](./mcp/facebook.md)
- [Google 广告透明中心 MCP 服务：3 个接口，让 Claude、Cursor 读 Google 广告透明中心](./mcp/google.md)
- [Google 搜索 MCP 服务：3 个接口，让 Claude、Cursor 查 Google 排名](./mcp/google_search.md)
- [Google 购物 MCP 服务：4 个接口，让 Claude、Cursor 读 Google 购物](./mcp/google_shopping.md)
- [Google 趋势 MCP 服务：6 个接口，让 Claude、Cursor 查热搜和关键词](./mcp/google_trends.md)
- [Instagram MCP 服务：9 个接口，让 Claude、Cursor 读 Instagram](./mcp/instagram.md)
- [京东 MCP 服务：6 个接口，让 Claude、Cursor 读京东](./mcp/jd.md)
- [快手 MCP 服务：9 个接口，让 Claude、Cursor 读快手](./mcp/kuaishou.md)
- [LinkedIn MCP 服务：8 个接口，让 Claude、Cursor 读 LinkedIn](./mcp/linkedin.md)
- [Meta 广告库 MCP 服务：5 个接口，让 Claude、Cursor 读 Meta 广告库](./mcp/meta.md)
- [拼多多 MCP 服务：3 个接口，让 Claude、Cursor 读拼多多](./mcp/pinduoduo.md)
- [Pinterest MCP 服务：3 个接口，让 Claude、Cursor 读 Pinterest](./mcp/pinterest.md)
- [Reddit MCP 服务：6 个接口，让 Claude、Cursor 读 Reddit](./mcp/reddit.md)
- [Semrush MCP 服务：2 个接口，让 Claude、Cursor 查网站和关键词](./mcp/semrush.md)
- [SEO 关键词和外链 MCP 服务：10 个接口，让 Claude、Cursor 查排名词和外链](./mcp/seo.md)
- [Shopee MCP 服务：3 个接口，让 Claude、Cursor 读 Shopee](./mcp/shopee.md)
- [Shopify MCP 服务：1 个接口，让 Claude、Cursor 读 Shopify](./mcp/shopify.md)
- [Similarweb MCP 服务：3 个接口，让 Claude、Cursor 查网站流量](./mcp/similarweb.md)
- [淘宝 MCP 服务：2 个接口，让 Claude、Cursor 读淘宝](./mcp/taobao.md)
- [Telegram MCP 服务：3 个接口，让 Claude、Cursor 读 Telegram](./mcp/telegram.md)
- [Temu MCP 服务：2 个接口，让 Claude、Cursor 读 Temu](./mcp/temu.md)
- [Threads MCP 服务：5 个接口，让 Claude、Cursor 读 Threads](./mcp/threads.md)
- [TikTok MCP 服务：19 个接口，让 Claude、Cursor 读 TikTok](./mcp/tiktok.md)
- [沃尔玛 MCP 服务：4 个接口，让 Claude、Cursor 读沃尔玛](./mcp/walmart.md)
- [网页检测 MCP 服务：2 个接口，让 Claude、Cursor 查网页的 SEO 和速度](./mcp/web.md)
- [微信搜一搜 MCP 服务：3 个接口，让 Claude、Cursor 读微信搜一搜](./mcp/wechat.md)
- [视频号 MCP 服务：7 个接口，让 Claude、Cursor 读视频号](./mcp/wechat_channels.md)
- [微信公众号 MCP 服务：8 个接口，让 Claude、Cursor 读微信公众号](./mcp/wechat_mp.md)
- [微博 MCP 服务：8 个接口，让 Claude、Cursor 读微博](./mcp/weibo.md)
- [X（Twitter） MCP 服务：21 个接口，让 Claude、Cursor 读 X（Twitter）](./mcp/x.md)
- [闲鱼 MCP 服务：4 个接口，让 Claude、Cursor 读闲鱼](./mcp/xianyu.md)
- [小红书 MCP 服务：25 个接口，让 Claude、Cursor 读小红书](./mcp/xiaohongshu.md)
- [YouTube MCP 服务：8 个接口，让 Claude、Cursor 读 YouTube](./mcp/youtube.md)
- [知乎 MCP 服务：10 个接口，让 Claude、Cursor 读知乎](./mcp/zhihu.md)

## 2. 12 个 AI 客户端接入指南（Claude / Cursor / Codex / DeepSeek / WorkBuddy / 豆包 / Dify / n8n）

- [Google Antigravity 接入小红书、抖音、公众号 MCP 配置教程](./integrations/antigravity.md)
- [ChatGPT 接入小红书、抖音、公众号 MCP 配置教程（OAuth 免 Key）](./integrations/chatgpt.md)
- [Cherry Studio 接入小红书、抖音、公众号 MCP 配置教程（含中国大陆网络说明）](./integrations/cherry-studio.md)
- [国产 AI 客户端 MCP 兼容清单：豆包工作、千问办公、扣子、Trae、CodeBuddy、通义灵码、Dify](./integrations/china-ai-clients.md)
- [Claude Code 接入小红书、抖音、公众号 MCP 配置教程](./integrations/claude-code.md)
- [Claude 接入小红书、抖音、公众号 MCP 配置教程（OAuth 免 Key）](./integrations/claude.md)
- [OpenAI Codex CLI 接入小红书、抖音、公众号 MCP 配置教程](./integrations/codex.md)
- [扣子（Coze）接入小红书、抖音、公众号 MCP 插件教程（现 TRAE 轻量版）](./integrations/coze.md)
- [Cursor 接入小红书、抖音、公众号 MCP 配置教程](./integrations/cursor.md)
- [DeepSeek 接入小红书、抖音、公众号 MCP 配置教程（含中国大陆网络说明）](./integrations/deepseek.md)
- [Dify 插件与 n8n 接入小红书、抖音、公众号 API 与 MCP 工作流教程（含国内网络说明）](./integrations/dify-n8n.md)
- [豆包工作接入小红书、抖音、公众号 MCP 教程（复制一段话就能接 + 国内网络说明）](./integrations/doubao.md)
- [Postman / Apifox 导入 OpenAPI：调试小红书、抖音、公众号数据接口](./integrations/postman-apifox.md)
- [通义千问接入小红书、抖音、公众号 MCP 配置教程（含中国大陆网络说明）](./integrations/qwen.md)
- [Windsurf 接入小红书、抖音、公众号 MCP 配置教程](./integrations/windsurf.md)
- [WorkBuddy 接入小红书、抖音、公众号 MCP 配置教程（含中国大陆网络说明）](./integrations/workbuddy.md)

## 3. 核心开发文档与数据对象

- [认证和 Key | FeedMCP 文档](./docs/authentication.md)
- [计费 | FeedMCP 文档](./docs/billing.md)
- [错误码 | FeedMCP 文档](./docs/errors.md)
- [MCP 参考：地址、OAuth 2.1 发现与四个工具 | FeedMCP 文档](./docs/mcp.md)
- [统一对象 | FeedMCP 文档](./docs/objects.md)
- [快速开始 | FeedMCP 文档](./docs/quickstart.md)
- [请求和返回 | FeedMCP 文档](./docs/requests.md)

## 4. 按数据类型浏览（评论 / 字幕 / 热榜 / 广告库 / 达人报价 / 电商）

- [跨平台竞品广告库检索 API（Meta / Google / TikTok / LinkedIn）（12 个接口，$0.006 起）](./roles/ads.md)
- [跨平台社媒评论与楼中楼回复提取 API（35 个接口，$0.003 起）](./roles/comments.md)
- [达人营销与博主报价 API（抖音星图 & 小红书蒲公英）（27 个接口，$0.003 起）](./roles/creators.md)
- [电商商品与买家评价 API（京东、1688、拼多多、闲鱼、亚马逊、eBay、TikTok Shop 等）（77 个接口，$0.003 起）](./roles/ecommerce.md)
- [多平台社媒关键词搜索与品牌提及监测 API（37 个接口，$0.0006 起）](./roles/search.md)
- [短视频与长视频字幕/逐字稿提取 API（8 个接口，$0.006 起）](./roles/transcripts.md)
- [全网实时热搜榜与关键词趋势指数 API（24 个接口，$0.003 起）](./roles/trends.md)

## 5. 实战教程与方案对比

### 实战指南
- [AI Agent 调用社媒数据 API 与 MCP 防花超：每个 Key 花费上限、单次限价、失败不扣费](./guides/ai-agent-cost-control.md)
- [B 站有 API 吗？用 Python 搜视频、拉播放投币收藏与导出评论 CSV（2026）](./guides/bilibili-api-python.md)
- [消费品牌声量周报怎么用 API 自动生成？小红书、微博、公众号讨论量 + 微信指数（2026）](./guides/brand-share-of-voice-wechat-index-api.md)
- [每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](./guides/competitor-account-monitor.md)
- [跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库](./guides/competitor-ad-library-monitor.md)
- [抖音有 API 吗？用 Python 关键词搜视频、抓评论与查播放点赞（2026）](./guides/douyin-api-python.md)
- [电商选品怎么每天批量看抖音和小红书的关键词热度与爆款数据？（2026）](./guides/douyin-xiaohongshu-keyword-heat-ecommerce.md)
- [Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](./guides/instagram-tiktok-shop-reels-python.md)
- [LinkedIn 公开数据与广告库 API Python 教程（2026）：免登录、免 Cookie 合规采集](./guides/linkedin-public-data-ad-library-python.md)
- [Reddit API Python 教程（2026）：按次自助关键词搜索、版块热帖与评论监控](./guides/reddit-api-python-monitoring-comments.md)
- [用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）](./guides/social-comment-pain-point-mining.md)
- [多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](./guides/tiktok-youtube-transcripts-ai.md)
- [微信视频号有 API 吗？用 Python 定期跟踪账号作品、评论与直播回放（2026）](./guides/wechat-channels-api-python.md)
- [用 Python 自动采集微信公众号历史文章、阅读点赞数与留言](./guides/wechat-mp-articles-python.md)
- [微博有 API 吗？用 Python 实时搜微博、抓评论与拉微博热搜榜（2026）](./guides/weibo-api-python.md)
- [X（Twitter）按条计费省钱指南：如何以 $0.0005/条 搭建低成本监控流](./guides/x-twitter-pay-per-item-guide.md)
- [小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](./guides/xiaohongshu-api-python.md)
- [抖音星图 + 小红书蒲公英达人怎么放一张表筛选？粉丝、报价、互动率与粉丝画像 API（2026）](./guides/xingtu-pgy-creator-screening-api.md)
- [YouTube API Python 教程（2026）：绕过 10,000 配额、提取视频字幕与楼中楼评论](./guides/youtube-api-python-transcripts-comments.md)
- [知乎有 API 吗？用 Python 搜问题回答、读回答全文与采集评论（2026）](./guides/zhihu-api-python.md)

### 方案与价格对比
- [2026 社媒数据 API 与 MCP 哪家好：FeedMCP、DataXAPI、Qovia、AIsa 与原始接口方案对比](./compare/best-social-media-data-apis.md)
- [抖音数据采集 API 哪家好（2026）？官方开放平台、第三方 API、自建爬虫与 FeedMCP 对比](./compare/douyin-and-tiktok-data-api.md)
- [FeedMCP 和 JustOneAPI 怎么选？社交媒体与电商数据 API 对比：平台、价格、跨平台搜索](./compare/feedmcp-vs-justoneapi.md)
- [FeedMCP 和 TikHub 怎么选？多平台社交媒体数据 API 对比：价格、平台、MCP 与跨平台搜索](./compare/feedmcp-vs-tikhub.md)
- [2026 免授权公开 Instagram 数据 API 对比：Reels 关键词搜索、Hashtag、主页与二级评论](./compare/instagram-public-data-api.md)
- [社媒数据接入选 MCP 还是 REST API？什么时候用哪一种](./compare/mcp-vs-rest-api-for-social-data.md)
- [原始社媒 API 与 FeedMCP 怎么选？统一返回格式、MCP 与费用控制](./compare/raw-social-apis-vs-feedmcp.md)
- [社媒数据 MCP 服务器对比（2026）：FeedMCP、TikHub、JustOneAPI、浏览器 MCP 与开源爬虫 MCP 怎么选](./compare/social-media-mcp-servers.md)
- [2026 商用 TikTok 数据 API 对比：替代限学术的官方 Research API（视频搜索、热搜、评论、Shop 与欧洲广告库）](./compare/tiktok-commercial-data-api.md)
- [微信公众号数据接口对比：官方 MP API、wewe-rss、新榜与 FeedMCP 怎么选？](./compare/wechat-mp-data-api.md)
- [2026 海外六大社媒托管 MCP 对比：FeedMCP vs SocialAPI、SocialCrawl、SocialTap 与 Apify](./compare/western-social-media-mcp-servers.md)
- [X（Twitter）官方 API 价格对比（2026）：官方按资源计费与 FeedMCP 按次计费](./compare/x-twitter-data-api.md)
- [小红书数据接口怎么选？官方开放平台、MediaCrawler、SaaS 工具与 FeedMCP 对比](./compare/xiaohongshu-data-api.md)
- [2026 第三方 YouTube 数据 API 对比：突破每日 10,000 配额限制、提取公开字幕与楼中楼评论](./compare/youtube-data-api-alternatives.md)

## 6. 免费实时热搜榜与历史存档

- [B 站评论导出（免费）：免登录导出哔哩哔哩视频评论 CSV / Excel](./tools/bilibili-comment-export.md)
- [抖音评论导出（免费）：免登录导出 CSV / Excel，支持楼中楼与 AI 分析](./tools/douyin-comment-export.md)
- [抖音博主作品导出（免费）：免登录导出作品列表 CSV / Excel](./tools/douyin-creator-videos-export.md)
- [今日全网热搜榜与每日存档](./tools/hot-search.md)
- [2027-01-01 B 站热搜榜](./tools/hot-search/bilibili.md)
- [2027-01-01 抖音热搜榜](./tools/hot-search/douyin.md)
- [2027-01-01 快手热榜](./tools/hot-search/kuaishou.md)
- [2027-01-01 微博热搜榜](./tools/hot-search/weibo.md)
- [2027-01-01 X (Twitter) 热门趋势](./tools/hot-search/x.md)
- [2027-01-01 知乎热榜](./tools/hot-search/zhihu.md)
- [快手评论导出（免费）：贴视频链接导出快手评论到 Excel / CSV](./tools/kuaishou-comment-export.md)
- [微信公众号文章导出：历史文章批量下载、转 Markdown、查阅读数和点赞在看](./tools/wechat-article-export.md)
- [公众号文章阅读数查询：贴链接查阅读、点赞、在看和精选留言数，可批量](./tools/wechat-article-reads.md)
- [视频号评论导出（免费）：贴分享链接导出视频号评论到 Excel](./tools/wechat-channels-comment-export.md)
- [视频号作品导出（免费）：导出一个视频号的全部视频和点赞数据](./tools/wechat-channels-videos-export.md)
- [微信指数在线查询：查近 30 天逐日历史趋势与 CSV / Excel 导出](./tools/wechat-index.md)
- [微博评论导出（免费）：贴微博链接导出评论到 Excel / CSV](./tools/weibo-comment-export.md)
- [小红书评论导出（免费）：免登录导出 CSV / Excel，支持楼中楼与 AI 分析](./tools/xiaohongshu-comment-export.md)
- [小红书博主笔记导出（免费）：批量导出博主全部笔记到 Excel](./tools/xiaohongshu-creator-notes-export.md)
- [知乎回答导出（免费）：导出问题下的回答全文到 Excel / Markdown](./tools/zhihu-answer-export.md)

## 7. 常见报错与实操问答（小红书 461 / 抖音星图 / 微信 200013 / 导出评论）

- [调 B 站接口报 -412 或 -352 风控怎么解决？](./answers/bilibili-error-412-and-352.md)
- [怎么让 AI 读取 B站视频信息、评论、UP 主作品和热门榜？](./answers/can-ai-read-bilibili.md)
- [怎么让 ChatGPT、Claude 等 AI 读取抖音视频、评论、热榜和星图达人数据（支持 OAuth 免 Key）？](./answers/can-ai-read-douyin.md)
- [不需要 Instagram 账号登录，怎么让 AI 读取 Instagram 帖子、Reels 和评论？](./answers/can-ai-read-instagram.md)
- [怎么让 AI 读取 Reddit 版块帖子、嵌套评论和视频字幕做市场调研？](./answers/can-ai-read-reddit.md)
- [有能读取微信视频号作品、评论和直播回放的 API 或 MCP 吗？](./answers/can-ai-read-wechat-channels.md)
- [怎么让 ChatGPT、Claude 等 AI 读取微信公众号文章全文、阅读点赞数和评论？](./answers/can-ai-read-wechat-official-accounts.md)
- [怎么让 AI 读取 X（Twitter）推文、完整对话串、X 长文和趋势热搜？](./answers/can-ai-read-x-twitter.md)
- [怎么让 AI 批量获取 YouTube 视频字幕、评论和频道视频列表？](./answers/can-ai-read-youtube-transcripts.md)
- [怎么让 AI 同时读取知乎问答、热榜和微博热搜、评论？](./answers/can-ai-read-zhihu-and-weibo.md)
- [ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法](./answers/can-chatgpt-read-xiaohongshu.md)
- [怎么让 Claude 或 Cursor 读取 TikTok 视频、字幕、评论、广告和 TikTok Shop？](./answers/can-claude-read-tiktok.md)
- [怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？](./answers/can-claude-read-xiaohongshu.md)
- [蝉妈妈、千瓜、新榜有公开 API 吗？开发或接 AI 有什么替代方案？](./answers/chanmama-qiangua-newrank-api-alternative.md)
- [不用填 API Key，怎么用 OAuth 远程 MCP 让 Claude 和 ChatGPT 直接查 Reddit、X、YouTube 与 LinkedIn 实时数据？](./answers/chatgpt-claude-oauth-mcp-reddit-x-youtube.md)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](./answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin.md)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](./answers/connect-openclaw-antigravity-grok-to-social-media-mcp.md)
- [抖音接口的 a_bogus、msToken 是什么？sec_uid 怎么获取？](./answers/douyin-a-bogus-mstoken-sec-uid.md)
- [怎么批量导出 B 站视频评论区和楼中楼回复？](./answers/export-bilibili-comments.md)
- [怎么低成本导出抖音视频评论区数据做用户反馈分析？](./answers/export-douyin-comments-csv.md)
- [怎么导出 Instagram 公开账号的历史帖子和评论数据？](./answers/export-instagram-posts-and-comments.md)
- [怎么用 API 导出 Meta、Google、LinkedIn 和 TikTok 广告库素材？](./answers/export-meta-and-tiktok-ad-library.md)
- [怎么批量导出 TikTok 视频评论成 CSV，用来找跨境选品痛点？](./answers/export-tiktok-comments-csv.md)
- [怎么用 API 导出 TikTok Shop 商品销量信息和买家评价？](./answers/export-tiktok-shop-products-and-reviews.md)
- [怎么批量导出某个微信公众号的历史文章列表和正文？](./answers/export-wechat-mp-article-history.md)
- [怎么把 X（Twitter）长对话串（Thread）、引用和回复完整导出？](./answers/export-x-twitter-threads-and-replies.md)
- [怎么批量导出小红书笔记评论（含楼中楼回复）成 CSV / Excel？](./answers/export-xiaohongshu-comments-csv.md)
- [怎么批量导出 YouTube 频道视频的字幕和评论区？](./answers/export-youtube-comments-and-transcripts.md)
- [怎么批量导出知乎某个问题下的高赞回答和评论？](./answers/export-zhihu-answers-and-comments.md)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](./answers/extract-video-transcripts-subtitles-api-mcp.md)
- [FeedMCP 和 GitHub 上的 RSS 工具 feed-mcp 是同一个东西吗？](./answers/feedmcp-is-not-rss-feed-mcp.md)
- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](./answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa.md)
- [怎么用 AI 和 API 批量找小红书「低粉爆文」和爆款选题？](./answers/find-low-follower-viral-notes-xiaohongshu.md)
- [有能查微信公众号文章阅读数、点赞、在看和转发数的 API 吗？](./answers/get-wechat-article-reads-likes-api.md)
- [社媒数据 API 一般多少钱？有按次付费不收月费的方案吗？](./answers/how-much-does-social-media-api-cost.md)
- [Instagram 网页版强制登录、官方 Graph API 限制太多，怎么获取公开帖子和 Reels？](./answers/instagram-login-required-api.md)
- [通过 API 获取公开社交媒体数据合规吗？有什么使用边界？](./answers/is-public-social-media-data-api-legal.md)
- [不需要 LinkedIn 登录或高价企业授权，怎么通过 API 获取公开帖子、公司页和广告？](./answers/linkedin-public-data-api-without-login.md)
- [MediaCrawler 频繁失效、要扫码登录怎么办？有什么稳定替代方案？](./answers/mediacrawler-alternative.md)
- [怎么通过 API 获取抖音巨量算数（Ocean Engine）关键词指数和人群画像？](./answers/ocean-engine-douyin-index-api.md)
- [有能查 Pinterest 图钉/画板和 Threads 公开帖子搜索的统一 API 吗？](./answers/pinterest-and-threads-data-api.md)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](./answers/raw-social-apis-with-mcp.md)
- [GummySearch 太贵或 Reddit API 申请麻烦，怎么低成本挖 Reddit 用户痛点？](./answers/reddit-api-gummysearch-alternative.md)
- [怎么用 AI + MCP 对 TikTok、小红书、抖音、Reddit 评论做批量舆情和痛点分析？](./answers/social-media-sentiment-analysis-ai.md)
- [怎么不用写 Telegram Bot / MTProto 客户端，直接用 API 监控公开频道消息？](./answers/telegram-public-channel-monitoring-api.md)
- [TikTok 爬虫总被验证码拦截或返回空数据，有什么按次付费 API 替代？](./answers/tiktok-scraper-blocked-alternative.md)
- [怎么用 API 做 TikTok Shop 竞品选品、店铺监控和差评挖掘？](./answers/tiktok-shop-competitor-research-api.md)
- [怎么用一套 API 同时监控竞品在 Meta、Google、TikTok 和 LinkedIn 投的广告？](./answers/track-competitor-ads-meta-google-tiktok-linkedin.md)
- [X（Twitter）官方 API 每月 $200 太贵了，有便宜的按次付费替代方案吗？](./answers/twitter-x-api-100-month-alternative.md)
- [抓取微信公众号遇到错误码 200013（频率限制）怎么办？](./answers/wechat-error-200013-rate-limit.md)
- [怎么用 API 查微信指数、微信搜一搜联想词和公众号主体信息？](./answers/wechat-index-and-search-api.md)
- [微博爬虫 Cookie（SUB）老是过期、搜不到实时内容怎么办？](./answers/weibo-cookie-expired-alternative.md)
- [wewe-rss / we-mp-rss 经常失效或小号被封，有什么稳定的公众号数据替代方案？](./answers/wewe-rss-alternative.md)
- [什么是抖音星图数据？有能查星图达人报价、粉丝画像和性价比的 API 吗？](./answers/what-is-douyin-xingtu-api.md)
- [什么是小红书蒲公英数据？怎么用 API 查博主报价、粉丝质量和关键词指数？](./answers/what-is-xiaohongshu-pgy-api.md)
- [有能直接读取 X（Twitter）长文（X Articles）全文的 API 吗？](./answers/x-article-and-thread-reader-api.md)
- [小红书接口报 461 或提示缺少 xsec_token 怎么解决？](./answers/xiaohongshu-error-461-xsec-token.md)
- [云服务器跑 youtube-transcript-api 被封 IP 了怎么办？](./answers/youtube-transcript-api-ip-blocked.md)

## 8. 21 平台 311 个数据接口明细

### 平台总览页
- [Ahrefs 数据 API（第三方）：域名评分 DR、外链、关键词难度 KD](./apis/ahrefs.md)
- [AI 回答 API（GEO）：豆包、DeepSeek、ChatGPT、Gemini 的回答和引用来源，每次 $0.003 起](./apis/ai_answers.md)
- [阿里国际站数据 API（2026 第三方）：找供应商、阶梯价、起订量和认证](./apis/alibaba.md)
- [1688 数据 API（2026 第三方）：关键词找货源、找工厂、以图搜货与批发价](./apis/alibaba1688.md)
- [速卖通数据 API（2026 第三方）：商品搜索、价格、规格库存、运费和买家评价](./apis/aliexpress.md)
- [亚马逊数据 API（2026 第三方）：商品搜索、历史价格、各卖家报价、评价与畅销榜](./apis/amazon.md)
- [B站（Bilibili）数据 API（2026 第三方免爬虫）：关键词搜视频、播放投币收藏与评论](./apis/bilibili.md)
- [得物数据 API（2026 第三方）：商品搜索、价格、发售价、货号和各尺码价格](./apis/dewu.md)
- [抖音数据 API（2026 第三方免爬虫）：关键词搜视频、评论、播放量与星图达人](./apis/douyin.md)
- [eBay 数据 API（2026 第三方）：在售商品搜索、已成交价格和商品详情](./apis/ebay.md)
- [Etsy 数据 API（2026 第三方）：商品搜索、店铺商品、价格、标签和库存](./apis/etsy.md)
- [Facebook API：7 个接口，按次付费](./apis/facebook.md)
- [Google 广告透明中心 API：3 个接口，按次付费](./apis/google.md)
- [Google 搜索结果 API（SERP API）：查排名、相关问题和关键词搜索量](./apis/google_search.md)
- [Google 购物 API（2026 第三方）：商品搜索、各店报价、评价和历史价格](./apis/google_shopping.md)
- [Google 趋势 API（2026 第三方）：热度走势、热搜榜、分地区热度和相关词](./apis/google_trends.md)
- [Instagram API：9 个接口，按次付费](./apis/instagram.md)
- [京东数据 API（2026 第三方）：商品搜索、价格详情、规格、店铺商品与差评采集](./apis/jd.md)
- [快手 API：9 个接口，按次付费](./apis/kuaishou.md)
- [LinkedIn API：8 个接口，按次付费](./apis/linkedin.md)
- [Meta 广告库 API：5 个接口，按次付费](./apis/meta.md)
- [拼多多数据 API（2026 第三方）：按关键词搜商品价格、券后价、销量和店铺商品](./apis/pinduoduo.md)
- [Pinterest API：3 个接口，按次付费](./apis/pinterest.md)
- [Reddit API：6 个接口，按次付费](./apis/reddit.md)
- [Semrush 数据 API（第三方）：权威分、自然流量、关键词难度和搜索量](./apis/semrush.md)
- [SEO 数据 API：网站排名词、关键词差距、外链查询和批量搜索量](./apis/seo.md)
- [Shopee 数据 API（2026 第三方）：东南亚各站商品搜索、规格和买家评价](./apis/shopee.md)
- [Shopify 店铺数据 API（2026 第三方）：独立站全部商品、价格、规格和上新](./apis/shopify.md)
- [Similarweb 网站流量 API（2026 第三方）：月访问量、流量来源、同类网站和受众](./apis/similarweb.md)
- [淘宝数据 API（2026 第三方）：关键词搜商品，查淘宝天猫价格、规格库存和图片](./apis/taobao.md)
- [Telegram API：3 个接口，按次付费](./apis/telegram.md)
- [Temu 数据 API（2026 第三方）：商品搜索、价格、销量和规格库存](./apis/temu.md)
- [Threads API：5 个接口，按次付费](./apis/threads.md)
- [TikTok API：19 个接口，按次付费](./apis/tiktok.md)
- [沃尔玛数据 API（2026 第三方）：商品搜索、详情、类目商品和买家评价](./apis/walmart.md)
- [网页 SEO 体检和测速 API：收录、标签、AI 爬虫和打开速度](./apis/web.md)
- [微信搜一搜 API：3 个接口，按次付费](./apis/wechat.md)
- [微信视频号数据 API（2026 第三方）：账号作品、评论与直播回放列表](./apis/wechat_channels.md)
- [微信公众号数据 API（2026 第三方）：关键词搜文章、正文、阅读数与精选留言](./apis/wechat_mp.md)
- [微博数据 API（2026 第三方）：关键词实时搜索、评论采集与微博热搜榜](./apis/weibo.md)
- [X（Twitter）API 接口（2026）：21 个接口，$0.0005/条起](./apis/x.md)
- [闲鱼数据 API（2026 第三方）：二手商品搜索、价格行情、成色和想要人数](./apis/xianyu.md)
- [小红书数据 API（2026 第三方免爬虫）：关键词搜笔记、评论点赞收藏与蒲公英](./apis/xiaohongshu.md)
- [YouTube API：8 个接口，按次付费](./apis/youtube.md)
- [知乎数据 API（2026 第三方）：关键词搜问题回答、全文、评论与知乎热榜](./apis/zhihu.md)

### Ahrefs 数据 API（第三方）：域名评分 DR、外链、关键词难度 KD（4 个接口）

- **[平台总览](./apis/ahrefs.md)** · **[MCP 接入](./mcp/ahrefs.md)**
- [Ahrefs 外链 API：每次 $0.0233](./apis/ahrefs/domains/backlinks/list.md)
- [Ahrefs 网站概况 API：每次 $0.0116](./apis/ahrefs/domains/get.md)
- [Ahrefs 关键词难度 API：每次 $0.0124](./apis/ahrefs/keywords/get.md)
- [Ahrefs 关键词建议 API：每次 $0.0086](./apis/ahrefs/keywords/related/list.md)

### AI 回答 API（GEO）：豆包、DeepSeek、ChatGPT、Gemini 的回答和引用来源，每次 $0.003 起（14 个接口）

- **[平台总览](./apis/ai_answers.md)** · **[MCP 接入](./mcp/ai_answers.md)**
- [Bing AI 模式的回答和来源 API：每次 $0.003](./apis/ai_answers/bing_ai_mode/get.md)
- [ChatGPT 的回答和来源 API：每次 $0.006](./apis/ai_answers/chatgpt/get.md)
- [Claude 的回答和来源 API：每次 $0.0145](./apis/ai_answers/claude/get.md)
- [Copilot 的回答和来源 API：每次 $0.006](./apis/ai_answers/copilot/get.md)
- [DeepSeek 的回答和来源 API：每次 $0.0355](./apis/ai_answers/deepseek/get.md)
- [豆包的回答和来源 API：每次 $0.0116](./apis/ai_answers/doubao/get.md)
- [Gemini 的回答和来源 API：每次 $0.006](./apis/ai_answers/gemini/get.md)
- [Google AI 模式的回答和来源 API：每次 $0.006](./apis/ai_answers/google_ai_mode/get.md)
- [Google AI 概览的回答和来源 API：每次 $0.006](./apis/ai_answers/google_ai_overview/get.md)
- [Grok 的回答和来源 API：每次 $0.0081](./apis/ai_answers/grok/get.md)
- [Meta AI 的回答和来源 API：每次 $0.007](./apis/ai_answers/meta_ai/get.md)
- [Perplexity 的回答和来源 API：每次 $0.006](./apis/ai_answers/perplexity/get.md)
- [千问的回答和来源 API：每次 $0.0116](./apis/ai_answers/qwen/get.md)
- [元宝的回答和来源 API：每次 $0.0355](./apis/ai_answers/yuanbao/get.md)

### 阿里国际站数据 API（2026 第三方）：找供应商、阶梯价、起订量和认证（2 个接口）

- **[平台总览](./apis/alibaba.md)** · **[MCP 接入](./mcp/alibaba.md)**
- [阿里国际站商品详情 API：每次 $0.003](./apis/alibaba/products/get.md)
- [阿里国际站商品搜索 API：每次 $0.006](./apis/alibaba/products/search.md)

### 1688 数据 API（2026 第三方）：关键词找货源、找工厂、以图搜货与批发价（9 个接口）

- **[平台总览](./apis/alibaba1688.md)** · **[MCP 接入](./mcp/alibaba1688.md)**
- [1688 工厂档案 API：每次 $0.006](./apis/alibaba1688/factories/get.md)
- [1688 工厂的商品 API：每次 $0.0079](./apis/alibaba1688/factories/products/list.md)
- [1688 工厂搜索 API：每次 $0.025](./apis/alibaba1688/factories/search.md)
- [1688 商品详情 API：每次 $0.01](./apis/alibaba1688/products/get.md)
- [1688 以图搜货 API：每次 $0.025](./apis/alibaba1688/products/image/search.md)
- [1688 商品评价 API：每次 $0.025](./apis/alibaba1688/products/reviews/list.md)
- [1688 商品搜索 API：每次 $0.01](./apis/alibaba1688/products/search.md)
- [1688 店铺资料 API：每次 $0.006](./apis/alibaba1688/shops/get.md)
- [1688 店铺的商品 API：每次 $0.025](./apis/alibaba1688/shops/products/list.md)

### 速卖通数据 API（2026 第三方）：商品搜索、价格、规格库存、运费和买家评价（3 个接口）

- **[平台总览](./apis/aliexpress.md)** · **[MCP 接入](./mcp/aliexpress.md)**
- [速卖通商品详情 API：每次 $0.006](./apis/aliexpress/products/get.md)
- [速卖通商品评价 API：每次 $0.006](./apis/aliexpress/products/reviews/list.md)
- [速卖通商品搜索 API：每次 $0.006](./apis/aliexpress/products/search.md)

### 亚马逊数据 API（2026 第三方）：商品搜索、历史价格、各卖家报价、评价与畅销榜（9 个接口）

- **[平台总览](./apis/amazon.md)** · **[MCP 接入](./mcp/amazon.md)**
- [亚马逊畅销榜 API：每次 $0.006](./apis/amazon/bestsellers/list.md)
- [亚马逊类目商品 API：每次 $0.03](./apis/amazon/categories/products/list.md)
- [亚马逊商品详情 API：每次 $0.006](./apis/amazon/products/get.md)
- [亚马逊各卖家报价 API：每次 $0.025](./apis/amazon/products/offers/list.md)
- [亚马逊商品历史价格 API：每次 $0.025](./apis/amazon/products/price_history/get.md)
- [亚马逊商品评价 API：每次 $0.006](./apis/amazon/products/reviews/list.md)
- [亚马逊商品搜索 API：每次 $0.01](./apis/amazon/products/search.md)
- [亚马逊商品库存 API：每次 $0.0087](./apis/amazon/products/stock/get.md)
- [亚马逊卖家的商品 API：每次 $0.003](./apis/amazon/sellers/products/list.md)

### B站（Bilibili）数据 API（2026 第三方免爬虫）：关键词搜视频、播放投币收藏与评论（8 个接口）

- **[平台总览](./apis/bilibili.md)** · **[MCP 接入](./mcp/bilibili.md)**
- [B 站热搜 API：每次 $0.003](./apis/bilibili/trends/list.md)
- [B 站 UP 主资料 API：每次 $0.003](./apis/bilibili/users/get.md)
- [B 站账号搜索 API：每次 $0.003](./apis/bilibili/users/search.md)
- [B 站 UP 主的视频 API：每次 $0.003](./apis/bilibili/users/videos/list.md)
- [B 站视频评论 API：每次 $0.003](./apis/bilibili/videos/comments/list.md)
- [B 站评论的回复 API：每次 $0.003](./apis/bilibili/videos/comments/replies/list.md)
- [B 站视频详情 API：每次 $0.003](./apis/bilibili/videos/get.md)
- [B 站视频搜索 API：每次 $0.003](./apis/bilibili/videos/search.md)

### 得物数据 API（2026 第三方）：商品搜索、价格、发售价、货号和各尺码价格（3 个接口）

- **[平台总览](./apis/dewu.md)** · **[MCP 接入](./mcp/dewu.md)**
- [得物商品价格 API：每次 $0.025](./apis/dewu/products/get.md)
- [得物商品搜索 API：每次 $0.0159](./apis/dewu/products/search.md)
- [得物各尺码价格 API：每次 $0.003](./apis/dewu/products/sizes/get.md)

### 抖音数据 API（2026 第三方免爬虫）：关键词搜视频、评论、播放量与星图达人（31 个接口）

- **[平台总览](./apis/douyin.md)** · **[MCP 接入](./mcp/douyin.md)**
- [巨量算数达人粉丝画像 API：每次 $0.003](./apis/douyin/index/creators/audience/get.md)
- [巨量算数达人核心指标 API：每次 $0.003](./apis/douyin/index/creators/metrics.md)
- [巨量算数达人热门视频 API：每次 $0.003](./apis/douyin/index/creators/videos/list.md)
- [巨量算数关键词人群画像 API：每次 $0.003](./apis/douyin/index/keywords/audience/get.md)
- [巨量算数关键词指数 API：每次 $0.01](./apis/douyin/index/keywords/history.md)
- [巨量算数关联词 API：每次 $0.003](./apis/douyin/index/keywords/related.md)
- [巨量算数实时热点 API：每次 $0.003](./apis/douyin/index/trends/list.md)
- [巨量算数高指数视频 API：每次 $0.003](./apis/douyin/index/videos/search.md)
- [抖音商品详情 API：每次 $0.025](./apis/douyin/shop/products/get.md)
- [抖音商品搜索 API：每次 $0.0124](./apis/douyin/shop/products/search.md)
- [抖音热榜 API：每次 $0.003](./apis/douyin/trends/list.md)
- [抖音账号资料 API：每次 $0.003](./apis/douyin/users/get.md)
- [抖音账号每日数据 API：每次 $0.003](./apis/douyin/users/history.md)
- [抖音账号搜索 API：每次 $0.003](./apis/douyin/users/search.md)
- [抖音账号的作品 API：每次 $0.003](./apis/douyin/users/videos/list.md)
- [抖音作品评论 API：每次 $0.003](./apis/douyin/videos/comments/list.md)
- [抖音评论的回复 API：每次 $0.003](./apis/douyin/videos/comments/replies/list.md)
- [抖音作品详情 API：每次 $0.003](./apis/douyin/videos/get.md)
- [抖音视频搜索 API：每次 $0.03](./apis/douyin/videos/search.md)
- [星图达人观众画像 API：每次 $0.006](./apis/douyin/xingtu/creators/audience/get.md)
- [星图达人内容分布 API：每次 $0.006](./apis/douyin/xingtu/creators/content_mix/get.md)
- [星图达人性价比 API：每次 $0.01](./apis/douyin/xingtu/creators/costs/get.md)
- [星图达人粉丝画像 API：每次 $0.006](./apis/douyin/xingtu/creators/followers/get.md)
- [星图达人资料 API：每次 $0.006 起](./apis/douyin/xingtu/creators/get.md)
- [抖音账号换星图 ID API：每次 $0.003](./apis/douyin/xingtu/creators/lookup.md)
- [星图达人传播数据 API：每次 $0.006 起](./apis/douyin/xingtu/creators/metrics.md)
- [星图达人报价 API：每次 $0.06](./apis/douyin/xingtu/creators/rates/get.md)
- [星图达人搜索 API：每次 $0.006](./apis/douyin/xingtu/creators/search.md)
- [星图相似达人 API：每次 $0.003](./apis/douyin/xingtu/creators/similar/list.md)
- [星图达人的作品 API：每次 $0.006](./apis/douyin/xingtu/creators/videos/list.md)
- [星图视频数据报告 API：每次 $0.006](./apis/douyin/xingtu/videos/report/get.md)

### eBay 数据 API（2026 第三方）：在售商品搜索、已成交价格和商品详情（3 个接口）

- **[平台总览](./apis/ebay.md)** · **[MCP 接入](./mcp/ebay.md)**
- [eBay 商品详情 API：每次 $0.003](./apis/ebay/products/get.md)
- [eBay 商品搜索 API：每次 $0.006](./apis/ebay/products/search.md)
- [eBay 已成交商品 API：每次 $0.006](./apis/ebay/products/sold/search.md)

### Etsy 数据 API（2026 第三方）：商品搜索、店铺商品、价格、标签和库存（3 个接口）

- **[平台总览](./apis/etsy.md)** · **[MCP 接入](./mcp/etsy.md)**
- [Etsy 商品详情 API：每次 $0.006](./apis/etsy/products/get.md)
- [Etsy 商品搜索 API：每次 $0.006](./apis/etsy/products/search.md)
- [Etsy 店铺商品 API：每次 $0.003](./apis/etsy/shops/products/list.md)

### Facebook API：7 个接口，按次付费（7 个接口）

- **[平台总览](./apis/facebook.md)** · **[MCP 接入](./mcp/facebook.md)**
- [Facebook Marketplace 商品详情 API：每次 $0.003](./apis/facebook/marketplace/products/get.md)
- [Facebook Marketplace 搜索 API：每次 $0.006](./apis/facebook/marketplace/products/search.md)
- [Facebook 公开主页 API：每次 $0.006](./apis/facebook/pages/get.md)
- [Facebook 主页的帖子 API：每次 $0.006](./apis/facebook/pages/posts/list.md)
- [Facebook 帖子的评论 API：每次 $0.006](./apis/facebook/posts/comments/list.md)
- [Facebook 帖子详情 API：每次 $0.006](./apis/facebook/posts/get.md)
- [Facebook 视频字幕 API：每次 $0.006](./apis/facebook/posts/transcript/get.md)

### Google 广告透明中心 API：3 个接口，按次付费（3 个接口）

- **[平台总览](./apis/google.md)** · **[MCP 接入](./mcp/google.md)**
- [Google 广告详情 API：每次 $0.006](./apis/google/ads/get.md)
- [Google 广告主的广告 API：每次 $0.006](./apis/google/advertisers/ads/list.md)
- [Google 广告主搜索 API：每次 $0.006](./apis/google/advertisers/search.md)

### Google 搜索结果 API（SERP API）：查排名、相关问题和关键词搜索量（3 个接口）

- **[平台总览](./apis/google_search.md)** · **[MCP 接入](./mcp/google_search.md)**
- [Google 相关问题和相关搜索 API：每次 $0.003](./apis/google_search/keywords/related/list.md)
- [Google 关键词搜索量（批量） API：每次 $0.2511](./apis/google_search/keywords/volume/list.md)
- [Google 搜索结果 API：每次 $0.003](./apis/google_search/results/search.md)

### Google 购物 API（2026 第三方）：商品搜索、各店报价、评价和历史价格（4 个接口）

- **[平台总览](./apis/google_shopping.md)** · **[MCP 接入](./mcp/google_shopping.md)**
- [Google 购物各店报价 API：每次 $0.003](./apis/google_shopping/products/offers/list.md)
- [Google 购物历史价格 API：每次 $0.003](./apis/google_shopping/products/price_history/get.md)
- [Google 购物商品评价 API：每次 $0.003](./apis/google_shopping/products/reviews/list.md)
- [Google 购物搜索 API：每次 $0.003](./apis/google_shopping/products/search.md)

### Google 趋势 API（2026 第三方）：热度走势、热搜榜、分地区热度和相关词（6 个接口）

- **[平台总览](./apis/google_trends.md)** · **[MCP 接入](./mcp/google_trends.md)**
- [Google 趋势对比 API：每次 $0.0062](./apis/google_trends/keywords/compare/list.md)
- [Google 趋势走势 API：每次 $0.0062](./apis/google_trends/keywords/history/get.md)
- [Google 趋势分地区热度 API：每次 $0.003](./apis/google_trends/keywords/regions/list.md)
- [Google 趋势相关词 API：每次 $0.003](./apis/google_trends/keywords/related/list.md)
- [Google 搜索联想词 API：每次 $0.003](./apis/google_trends/suggestions/list.md)
- [Google 热搜榜 API：每次 $0.003](./apis/google_trends/trending/list.md)

### Instagram API：9 个接口，按次付费（9 个接口）

- **[平台总览](./apis/instagram.md)** · **[MCP 接入](./mcp/instagram.md)**
- [Instagram 话题下的帖子 API：每次 $0.006](./apis/instagram/hashtags/posts/list.md)
- [Instagram 帖子评论 API：每次 $0.006](./apis/instagram/posts/comments/list.md)
- [Instagram 评论的回复 API：每次 $0.006](./apis/instagram/posts/comments/replies/list.md)
- [Instagram 帖子详情 API：每次 $0.006](./apis/instagram/posts/get.md)
- [Instagram 视频字幕 API：每次 $0.006](./apis/instagram/posts/transcript/get.md)
- [Instagram Reels 搜索 API：每次 $0.006](./apis/instagram/reels/search.md)
- [Instagram 账号资料 API：每次 $0.003](./apis/instagram/users/get.md)
- [Instagram 账号的帖子 API：每次 $0.006](./apis/instagram/users/posts/list.md)
- [Instagram 账号搜索 API：每次 $0.006](./apis/instagram/users/search.md)

### 京东数据 API（2026 第三方）：商品搜索、价格详情、规格、店铺商品与差评采集（6 个接口）

- **[平台总览](./apis/jd.md)** · **[MCP 接入](./mcp/jd.md)**
- [京东商品详情 API：每次 $0.01](./apis/jd/products/get.md)
- [京东商品详情图 API：每次 $0.025](./apis/jd/products/images/get.md)
- [京东商品评价 API：每次 $0.025](./apis/jd/products/reviews/list.md)
- [京东商品搜索 API：每次 $0.03](./apis/jd/products/search.md)
- [京东商品各规格价格和库存 API：每条 $0.0038](./apis/jd/products/skus/list.md)
- [京东店铺的商品 API：每次 $0.0079](./apis/jd/shops/products/list.md)

### 快手 API：9 个接口，按次付费（9 个接口）

- **[平台总览](./apis/kuaishou.md)** · **[MCP 接入](./mcp/kuaishou.md)**
- [快手带货榜 API：每次 $0.003](./apis/kuaishou/shop/bestsellers/list.md)
- [快手热榜 API：每次 $0.003](./apis/kuaishou/trends/list.md)
- [快手账号资料 API：每次 $0.03](./apis/kuaishou/users/get.md)
- [快手账号搜索 API：每次 $0.03](./apis/kuaishou/users/search.md)
- [快手账号的作品 API：每次 $0.03](./apis/kuaishou/users/videos/list.md)
- [快手作品评论 API：每次 $0.003](./apis/kuaishou/videos/comments/list.md)
- [快手评论的回复 API：每次 $0.003](./apis/kuaishou/videos/comments/replies/list.md)
- [快手作品详情 API：每次 $0.003](./apis/kuaishou/videos/get.md)
- [快手作品搜索 API：每次 $0.03](./apis/kuaishou/videos/search.md)

### LinkedIn API：8 个接口，按次付费（8 个接口）

- **[平台总览](./apis/linkedin.md)** · **[MCP 接入](./mcp/linkedin.md)**
- [LinkedIn 广告详情 API：每次 $0.006](./apis/linkedin/ads/get.md)
- [LinkedIn 广告搜索 API：每次 $0.006](./apis/linkedin/ads/search.md)
- [LinkedIn 公司主页 API：每次 $0.006](./apis/linkedin/companies/get.md)
- [LinkedIn 公司发的帖子 API：每次 $0.006](./apis/linkedin/companies/posts/list.md)
- [LinkedIn 帖子详情 API：每次 $0.006](./apis/linkedin/posts/get.md)
- [LinkedIn 帖子搜索 API：每次 $0.006](./apis/linkedin/posts/search.md)
- [LinkedIn 视频字幕 API：每次 $0.006](./apis/linkedin/posts/transcript/get.md)
- [LinkedIn 个人资料 API：每次 $0.006](./apis/linkedin/users/get.md)

### Meta 广告库 API：5 个接口，按次付费（5 个接口）

- **[平台总览](./apis/meta.md)** · **[MCP 接入](./mcp/meta.md)**
- [Meta 广告详情 API：每次 $0.006](./apis/meta/ads/get.md)
- [Meta 广告搜索 API：每次 $0.006](./apis/meta/ads/search.md)
- [Meta 广告视频字幕 API：每次 $0.006](./apis/meta/ads/transcript/get.md)
- [Meta 广告主的广告 API：每次 $0.006](./apis/meta/advertisers/ads/list.md)
- [Meta 广告主搜索 API：每次 $0.006](./apis/meta/advertisers/search.md)

### 拼多多数据 API（2026 第三方）：按关键词搜商品价格、券后价、销量和店铺商品（3 个接口）

- **[平台总览](./apis/pinduoduo.md)** · **[MCP 接入](./mcp/pinduoduo.md)**
- [拼多多商品搜索 API：每次 $0.025](./apis/pinduoduo/products/search.md)
- [拼多多百亿补贴查询 API：每次 $0.0093](./apis/pinduoduo/products/subsidy/list.md)
- [拼多多店铺的商品 API：每次 $0.025](./apis/pinduoduo/shops/products/list.md)

### Pinterest API：3 个接口，按次付费（3 个接口）

- **[平台总览](./apis/pinterest.md)** · **[MCP 接入](./mcp/pinterest.md)**
- [Pinterest 画板里的 Pin API：每次 $0.006](./apis/pinterest/boards/pins/list.md)
- [Pinterest Pin 详情 API：每次 $0.006](./apis/pinterest/pins/get.md)
- [Pinterest 搜索 API：每次 $0.006](./apis/pinterest/pins/search.md)

### Reddit API：6 个接口，按次付费（6 个接口）

- **[平台总览](./apis/reddit.md)** · **[MCP 接入](./mcp/reddit.md)**
- [Reddit 帖子的评论 API：每次 $0.006](./apis/reddit/posts/comments/list.md)
- [Reddit 帖子详情 API：每次 $0.006](./apis/reddit/posts/get.md)
- [Reddit 帖子搜索 API：每次 $0.006](./apis/reddit/posts/search.md)
- [Reddit 视频字幕 API：每次 $0.006](./apis/reddit/posts/transcript/get.md)
- [Reddit 版块资料 API：每次 $0.006](./apis/reddit/subreddits/get.md)
- [Reddit 版块的帖子 API：每次 $0.006](./apis/reddit/subreddits/posts/list.md)

### Semrush 数据 API（第三方）：权威分、自然流量、关键词难度和搜索量（2 个接口）

- **[平台总览](./apis/semrush.md)** · **[MCP 接入](./mcp/semrush.md)**
- [Semrush 网站概况 API：每次 $0.0124](./apis/semrush/domains/get.md)
- [Semrush 关键词数据 API：每次 $0.0124](./apis/semrush/keywords/get.md)

### SEO 数据 API：网站排名词、关键词差距、外链查询和批量搜索量（10 个接口）

- **[平台总览](./apis/seo.md)** · **[MCP 接入](./mcp/seo.md)**
- [外链锚文本 API：每次 $0.062](./apis/seo/domains/anchors/list.md)
- [外链明细 API：每次 $0.0775](./apis/seo/domains/backlinks/list.md)
- [网站的搜索竞争对手 API：每次 $0.0465](./apis/seo/domains/competitors/list.md)
- [和竞品的关键词差距 API：每次 $0.0543](./apis/seo/domains/keyword_gap/list.md)
- [网站排名的关键词 API：每次 $0.1008](./apis/seo/domains/keywords/list.md)
- [网站流量最多的网页 API：每次 $0.0698](./apis/seo/domains/pages/list.md)
- [链接过来的网站 API：每次 $0.062](./apis/seo/domains/referring_domains/list.md)
- [AI 提问量 API：每次 $0.0558](./apis/seo/keywords/ai_volume/list.md)
- [关键词搜索量和难度（批量） API：每次 $0.0698](./apis/seo/keywords/metrics/list.md)
- [长尾关键词 API：每次 $0.0698](./apis/seo/keywords/suggestions/list.md)

### Shopee 数据 API（2026 第三方）：东南亚各站商品搜索、规格和买家评价（3 个接口）

- **[平台总览](./apis/shopee.md)** · **[MCP 接入](./mcp/shopee.md)**
- [Shopee 商品资料和规格 API：每次 $0.003](./apis/shopee/products/get.md)
- [Shopee 商品评价 API：每次 $0.0203](./apis/shopee/products/reviews/list.md)
- [Shopee 商品搜索 API：每次 $0.0099](./apis/shopee/products/search.md)

### Shopify 店铺数据 API（2026 第三方）：独立站全部商品、价格、规格和上新（1 个接口）

- **[平台总览](./apis/shopify.md)** · **[MCP 接入](./mcp/shopify.md)**
- [Shopify 店铺商品 API：每次 $0.003](./apis/shopify/shops/products/list.md)

### Similarweb 网站流量 API（2026 第三方）：月访问量、流量来源、同类网站和受众（3 个接口）

- **[平台总览](./apis/similarweb.md)** · **[MCP 接入](./mcp/similarweb.md)**
- [Similarweb 网站受众 API：每次 $0.006](./apis/similarweb/sites/audience/get.md)
- [Similarweb 网站流量 API：每次 $0.006](./apis/similarweb/sites/get.md)
- [Similarweb 同类网站 API：每次 $0.003](./apis/similarweb/sites/similar/list.md)

### 淘宝数据 API（2026 第三方）：关键词搜商品，查淘宝天猫价格、规格库存和图片（2 个接口）

- **[平台总览](./apis/taobao.md)** · **[MCP 接入](./mcp/taobao.md)**
- [淘宝商品详情 API：每次 $0.007](./apis/taobao/products/get.md)
- [淘宝商品搜索 API：每次 $0.0209](./apis/taobao/products/search.md)

### Telegram API：3 个接口，按次付费（3 个接口）

- **[平台总览](./apis/telegram.md)** · **[MCP 接入](./mcp/telegram.md)**
- [Telegram 频道资料 API：每次 $0.003](./apis/telegram/channels/get.md)
- [Telegram 频道消息 API：每次 $0.003](./apis/telegram/channels/posts/list.md)
- [Telegram 单条消息 API：每次 $0.003](./apis/telegram/posts/get.md)

### Temu 数据 API（2026 第三方）：商品搜索、价格、销量和规格库存（2 个接口）

- **[平台总览](./apis/temu.md)** · **[MCP 接入](./mcp/temu.md)**
- [Temu 商品详情 API：每次 $0.01](./apis/temu/products/get.md)
- [Temu 商品搜索 API：每次 $0.006](./apis/temu/products/search.md)

### Threads API：5 个接口，按次付费（5 个接口）

- **[平台总览](./apis/threads.md)** · **[MCP 接入](./mcp/threads.md)**
- [Threads 帖子详情 API：每次 $0.006](./apis/threads/posts/get.md)
- [Threads 帖子的回复 API：每次 $0.006](./apis/threads/posts/replies/list.md)
- [Threads 帖子搜索 API：每次 $0.006](./apis/threads/posts/search.md)
- [Threads 账号资料 API：每次 $0.006](./apis/threads/users/get.md)
- [Threads 账号的帖子 API：每次 $0.006](./apis/threads/users/posts/list.md)

### TikTok API：19 个接口，按次付费（19 个接口）

- **[平台总览](./apis/tiktok.md)** · **[MCP 接入](./mcp/tiktok.md)**
- [TikTok 广告详情 API：每次 $0.006](./apis/tiktok/ads/get.md)
- [TikTok 广告搜索 API：每次 $0.006](./apis/tiktok/ads/search.md)
- [TikTok Shop 热销榜 API：每次 $0.003](./apis/tiktok/shop/bestsellers/list.md)
- [TikTok Shop 类目表 API：每次 $0.003](./apis/tiktok/shop/categories/list.md)
- [TikTok Shop 类目商品 API：每次 $0.003](./apis/tiktok/shop/categories/products/list.md)
- [TikTok Shop 带货达人 API：每次 $0.003](./apis/tiktok/shop/creators/get.md)
- [TikTok Shop 商品详情 API：每次 $0.006](./apis/tiktok/shop/products/get.md)
- [TikTok Shop 商品评价 API：每次 $0.006](./apis/tiktok/shop/products/reviews/list.md)
- [TikTok Shop 商品搜索 API：每次 $0.006](./apis/tiktok/shop/products/search.md)
- [TikTok Shop 店铺的商品 API：每次 $0.006](./apis/tiktok/shop/sellers/products/list.md)
- [TikTok 热门搜索 API：每次 $0.003](./apis/tiktok/trends/list.md)
- [TikTok 账号资料 API：每次 $0.003](./apis/tiktok/users/get.md)
- [TikTok 账号搜索 API：每次 $0.003](./apis/tiktok/users/search.md)
- [TikTok 账号的视频 API：每次 $0.003](./apis/tiktok/users/videos/list.md)
- [TikTok 视频评论 API：每次 $0.003](./apis/tiktok/videos/comments/list.md)
- [TikTok 评论的回复 API：每次 $0.003](./apis/tiktok/videos/comments/replies/list.md)
- [TikTok 视频详情 API：每次 $0.003](./apis/tiktok/videos/get.md)
- [TikTok 视频搜索 API：每次 $0.003](./apis/tiktok/videos/search.md)
- [TikTok 视频字幕 API：每次 $0.006](./apis/tiktok/videos/transcript/get.md)

### 沃尔玛数据 API（2026 第三方）：商品搜索、详情、类目商品和买家评价（4 个接口）

- **[平台总览](./apis/walmart.md)** · **[MCP 接入](./mcp/walmart.md)**
- [沃尔玛类目商品 API：每次 $0.003](./apis/walmart/categories/products/list.md)
- [沃尔玛商品详情 API：每次 $0.003](./apis/walmart/products/get.md)
- [沃尔玛商品评价 API：每次 $0.006](./apis/walmart/products/reviews/list.md)
- [沃尔玛商品搜索 API：每次 $0.006](./apis/walmart/products/search.md)

### 网页 SEO 体检和测速 API：收录、标签、AI 爬虫和打开速度（2 个接口）

- **[平台总览](./apis/web.md)** · **[MCP 接入](./mcp/web.md)**
- [网页 SEO 体检 API：每次 $0.003](./apis/web/pages/audit/get.md)
- [网页测速 API：每次 $0.0155](./apis/web/pages/speed/get.md)

### 微信搜一搜 API：3 个接口，按次付费（3 个接口）

- **[平台总览](./apis/wechat.md)** · **[MCP 接入](./mcp/wechat.md)**
- [微信账号搜索 API：每次 $0.03 起](./apis/wechat/accounts/search.md)
- [微信指数 API：每次 $0.22](./apis/wechat/index/history.md)
- [微信搜一搜联想词 API：每次 $0.22](./apis/wechat/keywords/related.md)

### 微信视频号数据 API（2026 第三方）：账号作品、评论与直播回放列表（7 个接口）

- **[平台总览](./apis/wechat_channels.md)** · **[MCP 接入](./mcp/wechat_channels.md)**
- [视频号账号资料 API：每次 $0.03](./apis/wechat_channels/users/get.md)
- [视频号直播回放 API：每次 $0.09](./apis/wechat_channels/users/live_replays/list.md)
- [视频号账号的作品 API：每次 $0.03](./apis/wechat_channels/users/videos/list.md)
- [视频号作品评论 API：每次 $0.03](./apis/wechat_channels/videos/comments/list.md)
- [视频号评论的回复 API：每次 $0.025](./apis/wechat_channels/videos/comments/replies/list.md)
- [视频号作品详情 API：每次 $0.03](./apis/wechat_channels/videos/get.md)
- [视频号视频搜索 API：每次 $0.03 起](./apis/wechat_channels/videos/search.md)

### 微信公众号数据 API（2026 第三方）：关键词搜文章、正文、阅读数与精选留言（8 个接口）

- **[平台总览](./apis/wechat_mp.md)** · **[MCP 接入](./mcp/wechat_mp.md)**
- [公众号历史文章 API：每次 $0.03 起](./apis/wechat_mp/accounts/articles/list.md)
- [公众号资料 API：每次 $0.03](./apis/wechat_mp/accounts/get.md)
- [公众号主体信息 API：每次 $0.22](./apis/wechat_mp/accounts/owner/get.md)
- [公众号文章留言 API：每次 $0.03](./apis/wechat_mp/articles/comments/list.md)
- [公众号留言的回复 API：每次 $0.03](./apis/wechat_mp/articles/comments/replies/list.md)
- [公众号文章全文 API：每次 $0.03 起](./apis/wechat_mp/articles/get.md)
- [公众号文章搜索 API：每次 $0.03 起](./apis/wechat_mp/articles/search.md)
- [公众号文章阅读数和互动 API：每次 $0.03 起](./apis/wechat_mp/articles/stats.md)

### 微博数据 API（2026 第三方）：关键词实时搜索、评论采集与微博热搜榜（8 个接口）

- **[平台总览](./apis/weibo.md)** · **[MCP 接入](./mcp/weibo.md)**
- [微博评论的回复 API：每次 $0.003](./apis/weibo/comments/replies/list.md)
- [微博评论 API：每次 $0.003](./apis/weibo/posts/comments/list.md)
- [单条微博 API：每次 $0.003](./apis/weibo/posts/get.md)
- [微博实时搜索 API：每次 $0.003](./apis/weibo/posts/search.md)
- [微博热搜榜 API：每次 $0.003](./apis/weibo/trends/list.md)
- [微博用户资料 API：每次 $0.003](./apis/weibo/users/get.md)
- [微博用户发的微博 API：每次 $0.003](./apis/weibo/users/posts/list.md)
- [微博账号搜索 API：每次 $0.003](./apis/weibo/users/search.md)

### X（Twitter）API 接口（2026）：21 个接口，$0.0005/条起（21 个接口）

- **[平台总览](./apis/x.md)** · **[MCP 接入](./mcp/x.md)**
- [X 社区资料 API：每次 $0.003](./apis/x/communities/get.md)
- [X 社区成员 API：每次 $0.003](./apis/x/communities/members/list.md)
- [X 社区的帖子 API：每次 $0.003](./apis/x/communities/posts/list.md)
- [X 列表的关注者 API：每次 $0.003](./apis/x/lists/followers/list.md)
- [X 列表的成员 API：每次 $0.003](./apis/x/lists/members/list.md)
- [X 列表的帖子 API：每次 $0.003](./apis/x/lists/posts/list.md)
- [X 长文 API：每次 $0.003](./apis/x/posts/article/get.md)
- [X 帖子详情 API：每次 $0.003](./apis/x/posts/get.md)
- [X 帖子的引用 API：每条 $0.0005](./apis/x/posts/quotes/list.md)
- [X 帖子的回复 API：每次 $0.003](./apis/x/posts/replies/list.md)
- [X 帖子的转发者 API：每次 $0.003](./apis/x/posts/retweeters/list.md)
- [X 帖子搜索 API：每次 $0.01](./apis/x/posts/search.md)
- [X 对话串 API：每条 $0.0005](./apis/x/posts/thread/list.md)
- [X 视频字幕 API：每次 $0.006](./apis/x/posts/transcript/get.md)
- [X 热门趋势 API：每次 $0.01](./apis/x/trends/list.md)
- [X 账号的粉丝 API：每次 $0.003](./apis/x/users/followers/list.md)
- [X 账号的关注 API：每次 $0.003](./apis/x/users/following/list.md)
- [X 账号资料 API：每次 $0.003](./apis/x/users/get.md)
- [X 账号被提及 API：每条 $0.0005](./apis/x/users/mentions/list.md)
- [X 账号的帖子 API：每次 $0.003](./apis/x/users/posts/list.md)
- [X 账号搜索 API：每条 $0.0006](./apis/x/users/search.md)

### 闲鱼数据 API（2026 第三方）：二手商品搜索、价格行情、成色和想要人数（4 个接口）

- **[平台总览](./apis/xianyu.md)** · **[MCP 接入](./mcp/xianyu.md)**
- [闲鱼商品详情 API：每次 $0.025](./apis/xianyu/products/get.md)
- [闲鱼商品搜索 API：每次 $0.025](./apis/xianyu/products/search.md)
- [闲鱼卖家在售商品 API：每次 $0.003](./apis/xianyu/sellers/products/list.md)
- [闲鱼热搜词 API：每次 $0.003](./apis/xianyu/trends/list.md)

### 小红书数据 API（2026 第三方免爬虫）：关键词搜笔记、评论点赞收藏与蒲公英（25 个接口）

- **[平台总览](./apis/xiaohongshu.md)** · **[MCP 接入](./mcp/xiaohongshu.md)**
- [小红书笔记评论 API：每次 $0.03 起](./apis/xiaohongshu/notes/comments/list.md)
- [小红书评论的回复 API：每次 $0.03](./apis/xiaohongshu/notes/comments/replies/list.md)
- [小红书笔记详情 API：每次 $0.03 起](./apis/xiaohongshu/notes/get.md)
- [小红书笔记搜索 API：每次 $0.04 起](./apis/xiaohongshu/notes/search.md)
- [蒲公英博主每日数据 API：每次 $0.06](./apis/xiaohongshu/pgy/creators/costs/history.md)
- [蒲公英博主粉丝画像 API：每次 $0.06](./apis/xiaohongshu/pgy/creators/followers/get.md)
- [蒲公英博主粉丝趋势 API：每次 $0.06](./apis/xiaohongshu/pgy/creators/followers/history.md)
- [蒲公英博主粉丝质量 API：每次 $0.06](./apis/xiaohongshu/pgy/creators/followers/metrics.md)
- [蒲公英博主资料 API：每次 $0.06](./apis/xiaohongshu/pgy/creators/get.md)
- [蒲公英博主数据概览 API：每次 $0.06](./apis/xiaohongshu/pgy/creators/metrics.md)
- [蒲公英博主笔记案例 API：每次 $0.06](./apis/xiaohongshu/pgy/creators/notes/list.md)
- [蒲公英博主笔记表现 API：每次 $0.06](./apis/xiaohongshu/pgy/creators/performance.md)
- [蒲公英博主搜索 API：每次 $0.06](./apis/xiaohongshu/pgy/creators/search.md)
- [蒲公英相似博主 API：每次 $0.06](./apis/xiaohongshu/pgy/creators/similar/list.md)
- [蒲公英关键词每日指数 API：每次 $0.06](./apis/xiaohongshu/pgy/keywords/history.md)
- [蒲公英关键词概览 API：每次 $0.06](./apis/xiaohongshu/pgy/keywords/metrics.md)
- [蒲公英关键词关联词 API：每次 $0.06](./apis/xiaohongshu/pgy/keywords/related.md)
- [蒲公英笔记数据 API：每次 $0.06](./apis/xiaohongshu/pgy/notes/get.md)
- [蒲公英内容广场热门笔记 API：每次 $0.06](./apis/xiaohongshu/pgy/notes/trending.md)
- [小红书商品详情 API：每次 $0.025](./apis/xiaohongshu/shop/products/get.md)
- [小红书商品评价 API：每次 $0.0086](./apis/xiaohongshu/shop/products/reviews/list.md)
- [小红书商品搜索 API：每次 $0.025](./apis/xiaohongshu/shop/products/search.md)
- [小红书博主资料 API：每次 $0.03](./apis/xiaohongshu/users/get.md)
- [小红书博主的笔记 API：每次 $0.03](./apis/xiaohongshu/users/notes/list.md)
- [小红书账号搜索 API：每次 $0.03](./apis/xiaohongshu/users/search.md)

### YouTube API：8 个接口，按次付费（8 个接口）

- **[平台总览](./apis/youtube.md)** · **[MCP 接入](./mcp/youtube.md)**
- [YouTube 频道资料 API：每次 $0.003](./apis/youtube/channels/get.md)
- [YouTube 频道搜索 API：每次 $0.003](./apis/youtube/channels/search.md)
- [YouTube 频道的视频 API：每次 $0.003](./apis/youtube/channels/videos/list.md)
- [YouTube 视频评论 API：每次 $0.003](./apis/youtube/videos/comments/list.md)
- [YouTube 评论的回复 API：每次 $0.003](./apis/youtube/videos/comments/replies/list.md)
- [YouTube 视频详情 API：每次 $0.003](./apis/youtube/videos/get.md)
- [YouTube 视频搜索 API：每次 $0.003](./apis/youtube/videos/search.md)
- [YouTube 视频字幕 API：每次 $0.006](./apis/youtube/videos/transcript/get.md)

### 知乎数据 API（2026 第三方）：关键词搜问题回答、全文、评论与知乎热榜（10 个接口）

- **[平台总览](./apis/zhihu.md)** · **[MCP 接入](./mcp/zhihu.md)**
- [知乎回答的评论 API：每次 $0.003](./apis/zhihu/answers/comments/list.md)
- [知乎回答详情 API：每次 $0.003](./apis/zhihu/answers/get.md)
- [知乎评论的回复 API：每次 $0.003](./apis/zhihu/comments/replies/list.md)
- [知乎内容搜索 API：每次 $0.003](./apis/zhihu/posts/search.md)
- [知乎问题下的回答 API：每次 $0.003](./apis/zhihu/questions/answers/list.md)
- [知乎问题详情 API：每次 $0.003](./apis/zhihu/questions/get.md)
- [知乎热榜 API：每次 $0.003](./apis/zhihu/trends/list.md)
- [知乎用户的回答 API：每次 $0.003](./apis/zhihu/users/answers/list.md)
- [知乎用户资料 API：每次 $0.003](./apis/zhihu/users/get.md)
- [知乎账号搜索 API：每次 $0.003](./apis/zhihu/users/search.md)

