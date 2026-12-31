---
title: "社媒舆情 API：一把 Key 搜 16 个平台的公开内容，采集评论和二级回复 | FeedMCP"
description: "给舆情看板和社媒监测用的数据 API：16 个平台按关键词搜公开内容，15 个平台取评论，11 个平台取二级回复。$0.003/次起（微博/B 站/知乎/TikTok/YouTube 搜索与抖音评论均 $0.003/次，单页 20–50 条折合单条约 $0.0001；小红书/抖音主搜索/公众号按上游成本 $0.03–$0.04/次），失败不收费，也能用 MCP 接给 AI。"
canonical: "https://feedmcp.com/zh/social-listening-api/"
---
# 社媒舆情 API：一把 Key 搜 16 个平台的公开内容，采集评论和二级回复

**FeedMCP 是一个按次付费的社媒数据 API，适合小团队搭舆情看板：用一把 Key 按关键词搜索 16 个平台的公开内容，对感兴趣的内容采集评论（15 个平台）和二级回复（11 个平台）。** 所有平台返回同一套字段，翻页统一用 cursor，$0.003/次起（微博/B 站/知乎/TikTok/YouTube 搜索与抖音评论均 $0.003/次，单页 20–50 条折合单条约 $0.0001；小红书/抖音主搜索/公众号按上游成本透明计价 $0.03–$0.04/次），失败不收费；同一把 Key 也能通过 MCP 让 AI 直接取数据。

## 每个平台能做什么

下表按接口目录自动生成，价格是实时价格（2026-12-31），点开可以看参数和返回示例。「只看新内容」指搜索接口能按最新排序或按时间范围筛选。

| 平台 | 关键词搜索内容 | 只看新内容 | 评论 | 二级回复 |
| --- | --- | --- | --- | --- |
| **微博** | [✓ $0.003](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 实时搜索，默认按最新 | [✓ $0.003](https://feedmcp.com/zh/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | [✓ $0.003](https://feedmcp.com/zh/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| **B 站** | [✓ $0.003](https://feedmcp.com/zh/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | sort=latest | [✓ $0.003](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | [✓ $0.003](https://feedmcp.com/zh/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| **知乎** | [✓ $0.003](https://feedmcp.com/zh/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | — | [✓ $0.003](https://feedmcp.com/zh/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | [✓ $0.003](https://feedmcp.com/zh/apis/zhihu/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| **抖音** | [✓ $0.03](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | sort=latest · 时间范围 | [✓ $0.003](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | [✓ $0.003](https://feedmcp.com/zh/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| **小红书** | [✓ $0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12）](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | sort=latest · 时间范围 | [✓ $0.03（自动选择备用线路时 $0.07 / $0.10）](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | [✓ $0.03](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| **快手** | [✓ $0.03](https://feedmcp.com/zh/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | — | [✓ $0.003](https://feedmcp.com/zh/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | [✓ $0.003](https://feedmcp.com/zh/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| **微信公众号** | [✓ $0.03（自动选择备用线路时 $0.11）](https://feedmcp.com/zh/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | sort=latest · 时间范围 | [✓ $0.03](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | [✓ $0.03](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| **视频号** | [✓ $0.03（自动选择备用线路时 $0.11）](https://feedmcp.com/zh/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | sort=latest · 时间范围 | [✓ $0.03](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | [✓ $0.025](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| **TikTok** | [✓ $0.003](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 时间范围 | [✓ $0.003](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | [✓ $0.003](https://feedmcp.com/zh/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| **YouTube** | [✓ $0.003](https://feedmcp.com/zh/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 时间范围 | [✓ $0.003](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | [✓ $0.003](https://feedmcp.com/zh/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| **Instagram** | [✓ $0.006](https://feedmcp.com/zh/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | — | [✓ $0.006](https://feedmcp.com/zh/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | [✓ $0.006](https://feedmcp.com/zh/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) |
| **X** | [✓ $0.01](https://feedmcp.com/zh/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | sort=latest | [✓ $0.003](https://feedmcp.com/zh/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | — |
| **Threads** | [✓ $0.006](https://feedmcp.com/zh/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | — | [✓ $0.006](https://feedmcp.com/zh/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | — |
| **Reddit** | [✓ $0.006](https://feedmcp.com/zh/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | sort=new · 时间范围 | [✓ $0.006](https://feedmcp.com/zh/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | — |
| **LinkedIn** | [✓ $0.006](https://feedmcp.com/zh/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 时间范围 | — | — |
| **Facebook** | — | — | [✓ $0.006](https://feedmcp.com/zh/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | — |
| **Pinterest** | [✓ $0.006](https://feedmcp.com/zh/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | — | — | — |

另外还有账号资料、账号发布列表、帖子详情、热搜榜和视频字幕等接口，见[全部接口](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)。

<a id="cross-platform-search"></a>

## 一次搜多个平台：跨平台搜索

不想自己并发调用各平台的话，用 `GET /v1/search/posts`（MCP 里是 `search.posts`）：`platforms` 传要搜的平台，比如 `weibo,douyin,bilibili`，或者 `cn`、`global`、`all`。`sort=latest`（默认）时结果按发布时间合并成一个列表；返回里的 `meta.platforms` 写明每个平台成功没有、几条、收了多少。**只收成功返回的平台，失败或超时的平台不收费**；翻页传 `next_cursor`，只会继续搜还有下一页的平台。

```bash
curl "https://api.feedmcp.com/v1/search/posts?keyword=iPhone%2017&platforms=weibo,douyin,bilibili" -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

各平台基础价与单独调用相同。小红书和公众号可能自动切换至备用档位。可用 X-Max-Price 或 max_price 限制整次请求费用。

| 平台 | 基础价 | 含备用最高价 |
| --- | --- | --- |
| 微博 | $0.003 | $0.003 |
| 小红书 | $0.04 | $0.12 |
| 抖音 | $0.03 | $0.03 |
| 快手 | $0.03 | $0.03 |
| B 站 | $0.003 | $0.003 |
| 知乎 | $0.003 | $0.003 |
| 微信公众号 | $0.03 | $0.11 |
| 视频号 | $0.03 | $0.11 |
| TikTok | $0.003 | $0.003 |
| YouTube | $0.003 | $0.003 |
| Instagram | $0.006 | $0.006 |
| X | $0.01 | $0.01 |
| Threads | $0.006 | $0.006 |
| Reddit | $0.006 | $0.006 |
| LinkedIn | $0.006 | $0.006 |
| Pinterest | $0.006 | $0.006 |
| **cn（国内 8 个）** | **$0.169** | $0.409 |
| **global（海外 8 个）** | **$0.046** | $0.046 |
| **all（全部 16 个）** | **$0.215** | $0.455 |

## 和直接接原始接口、自己写爬虫比

| 舆情看板要处理的事 | FeedMCP | 原始接口 / 自建爬虫 |
| --- | --- | --- |
| 字段 | 所有平台同一套：id、url、text、created_at、author、metrics | 每个平台结构不同，要自己写转换 |
| 翻页 | 统一传上一页返回的 cursor | 各平台的 page、offset、max_cursor 各不相同 |
| 失败 | 失败不收费，返回里写明能不能重试 | 部分接口报错或空结果也扣费，要自己判断 |
| 重复扣费 | 传 Idempotency-Key，24 小时内重试只收一次 | 自己实现 |
| 控制花费 | 每把 Key 设花费上限，单次调用用 X-Max-Price 限价 | 自己做额度控制 |
| 给 AI 用 | 同一把 Key 直接作为 MCP 服务器使用 | 要自己包装成工具 |
| 总成本 | 按调用付费，字段、翻页、重试和限额都不用自己维护 | 接口费之外，还要工程师长期维护 |

要同时看国内外多个平台、想少写代码、不想养人维护爬虫，FeedMCP 更合适：字段、翻页、失败重试和花费控制都已经做好。

## 舆情看板怎么接：定时搜关键词，再翻页取评论

1. **定时搜索**：每小时（或你需要的频率）对每个关键词、每个平台调一次搜索接口；支持的平台传 `sort=latest` 只看最新。
2. **去重入库**：用「平台 + id」去重，只处理新出现的内容。`created_at`、`metrics` 这些字段每个平台都一样。
3. **取评论**：对新内容调评论接口，用返回里的 `page.next_cursor` 翻页，到你要的页数或没有下一页就停。
4. **二级回复**：需要看评论下的讨论时，再调「评论的回复」接口。
5. **分析**：情感、话题、摘要交给你自己的模型，或者让 AI 通过 MCP 直接取数据来做。

Python 示例（微博、抖音、B 站、TikTok、YouTube）：

```python
import os, time, requests

API = "https://api.feedmcp.com"
HEADERS = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}
KEYWORDS = ["your brand", "competitor"]
# platform: (search endpoint, comments endpoint, extra search params)
PLATFORMS = {
    "weibo": ("/v1/weibo/posts/search", "/v1/weibo/posts/comments/list", {}),
    "bilibili": ("/v1/bilibili/videos/search", "/v1/bilibili/videos/comments/list", {"sort": "latest"}),
    "douyin": ("/v1/douyin/videos/search", "/v1/douyin/videos/comments/list", {"sort": "latest"}),
    "tiktok": ("/v1/tiktok/videos/search", "/v1/tiktok/videos/comments/list", {}),
    "youtube": ("/v1/youtube/videos/search", "/v1/youtube/videos/comments/list", {}),
}

def get(path, **params):
    r = requests.get(API + path, params=params, headers=HEADERS, timeout=60)
    body = r.json()
    if r.status_code != 200:
        # body["retry"] says whether retrying makes sense; failed calls are free
        raise RuntimeError(f'{body["code"]}: {body["message"]}')
    return body

seen = set()  # use your database in production

def poll():
    for kw in KEYWORDS:
        for platform, (search, comments, extra) in PLATFORMS.items():
            posts = get(search, keyword=kw, **extra)["data"]["items"]
            for post in posts:
                key = (platform, post["id"])
                if key in seen:
                    continue
                seen.add(key)
                save_post(kw, post)  # id, url, text, created_at, author, metrics
                cursor = None
                for _ in range(2):  # at most 2 pages of comments per new post
                    page = get(comments, id=post["id"], **({"cursor": cursor} if cursor else {}))
                    save_comments(post, page["data"]["items"])
                    cursor = page["page"]["next_cursor"]
                    if not cursor:
                        break

while True:
    poll()
    time.sleep(3600)
```

完整的请求和返回格式见[快速开始](https://feedmcp.com/zh/docs/quickstart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)；不写代码的话，在 Claude、Cursor 里接上 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) 直接说「搜一下这周微博和小红书上关于某品牌的讨论，并整理评论」也可以。

## 成本估算

| 项目 | 每天调用 | 每天费用 |
| --- | --- | --- |
| 搜索：10 个关键词 × 微博、B 站、抖音 × 每小时一次 | 720 | $8.64 |
| 评论：每天 300 条新内容 × 每条 2 页 | 600 | $1.80 |
| **合计** | 1320 | **$10.44**（约 $313/月） |

实际费用取决于关键词数、轮询频率、平台和每条内容取几页评论。小红书、抖音、公众号、视频号的搜索单价较高，可以降低轮询频率，或只对互动量高的内容取评论。

## 限制

- 只取公开内容，不能取私信、私密账号或需要登录才能看到的内容。
- 不推送，需要你自己定时轮询。
- 每页条数由平台决定，用 cursor 翻页。
- LinkedIn、Pinterest 目前只有搜索没有评论，Facebook 只有评论没有搜索；缺的接口可以在[路线图](https://feedmcp.com/zh/roadmap/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)提需求。

## 常见问题

### FeedMCP 能用来做跨平台舆情看板吗？

能。用同一把 Key 按关键词搜索 16 个平台的公开内容（微博、小红书、抖音、快手、B 站、知乎、公众号、视频号、TikTok、YouTube、Instagram、X、Threads、Reddit、LinkedIn、Pinterest），再对感兴趣的内容取评论（15 个平台）和二级回复（11 个平台）。所有平台返回同样的字段，翻页都用 cursor。

### 能采集评论下面的二级回复吗？

能，微博、B 站、知乎、抖音、小红书、快手、微信公众号、视频号、TikTok、YouTube、Instagram 都有「评论的回复」接口。X 和 Threads 的评论本身就是帖子的回复，用回复列表接口取。

### 能一次请求搜所有平台吗？

能。用[跨平台搜索](#cross-platform-search)（`/v1/search/posts`，MCP 里是 `search.posts`），platforms 传要搜的平台或 cn、global、all，结果合并成一个列表，只收成功返回的平台，每个平台比单独调它的搜索更便宜。需要单独控制某个平台的排序、时间筛选时，再用各平台自己的搜索接口。

### 舆情监测大概要花多少钱？

按次付费，没有月费，$0.003/次起。微博、知乎、B 站、TikTok、YouTube 搜索与抖音评论均为 $0.003/次（每页 20–50 条折合单条约 $0.0001）；小红书、抖音主搜索、公众号按上游成本透明计价 $0.03–$0.04/次。上面有一个按 10 个关键词、3 个平台、每小时轮询算出的每天费用。可以给每把 Key 设花费上限，单次调用用 X-Max-Price 限价。

### 失败或没有结果会收费吗？

调用失败不收费。搜索接口没有搜到结果也按一次收费，因为平台确实做了这次搜索（小红书笔记搜索除外，没有结果不收费）；评论接口没有评论时不收费。每个接口页都写了它的收费规则。

### 会实时推送新帖子吗？

不会，FeedMCP 是拉取式 API：由你的定时任务按需要的频率轮询（例如每小时一次），用帖子 ID 去重。微博搜索本身就是实时搜索；小红书、抖音、B 站、公众号、视频号可以传 sort=latest 只看最新。

### 能直接做情感分析或摘要吗？

FeedMCP 只提供原始的公开数据，不做情感判断。可以把评论交给你自己的模型；也可以把 FeedMCP 作为 [MCP 服务器](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)接进 Claude、ChatGPT、Cursor 等客户端，让 AI 直接取数据并总结。

### 可以先免费试吗？

可以。在[控制台](https://feedmcp.com/zh/console/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)注册即送 $0.10 试用额度，不用绑卡；接口目录、价格和参数说明免费查看。

## 相关页面

- [全部接口和价格](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
- [定价](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
- [社媒数据 API 与 MCP 横评](https://feedmcp.com/zh/compare/best-social-media-data-apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
- [各平台官方 API 价格与限制](https://feedmcp.com/zh/official-api-pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
- [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

---

网页版: https://feedmcp.com/zh/social-listening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site

---

> 在线文档：[https://feedmcp.com/zh/social-listening-api/](https://feedmcp.com/zh/social-listening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
