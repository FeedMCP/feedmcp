---
title: "每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群 | FeedMCP"
description: "每天查一遍竞品在抖音、小红书、公众号、视频号、B 站、微博和快手的账号，有新内容或数据突然变好就推送到飞书、钉钉或企业微信。附能直接跑的 Python 脚本，抖音一个账号一个月约 $0.09。"
canonical: "https://feedmcp.com/zh/guides/competitor-account-monitor/"
---
[技术指南](../guides.md)


# 每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群

把竞品账号写成一份名单，每天定时查一遍，只把**新发的内容**和**数据明显高于平时的内容**推到群里。不用登录这些平台，也不用挂一台手机。抖音、B 站、微博每个账号一个月约 **$0.09**，小红书、公众号、视频号和快手约 **$0.90**，没查到不收费。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [抖音账号的作品](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/users/videos/list` | $0.003 |
| [小红书博主的笔记](https://feedmcp.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/xiaohongshu/users/notes/list` | $0.03 |
| [公众号历史文章](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_mp/accounts/articles/list` | $0.03（自动选择备用线路时 $0.06） |
| [视频号账号的作品](https://feedmcp.com/zh/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_channels/users/videos/list` | $0.03 |
| [B 站 UP 主的视频](https://feedmcp.com/zh/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/bilibili/users/videos/list` | $0.003 |
| [微博用户发的微博](https://feedmcp.com/zh/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/weibo/users/posts/list` | $0.003 |
| [快手账号的作品](https://feedmcp.com/zh/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/kuaishou/users/videos/list` | $0.03 |

## 实现步骤

### 1. 列出要盯的账号，换成账号 ID

每个平台认的 ID 不一样，下面的「各平台的账号 ID 在哪里找」逐个说明。查到的 ID 记下来，以后每天直接用。

### 2. 建一个群机器人，拿到 Webhook 地址

在飞书、钉钉或企业微信群里添加自定义机器人，复制它的 Webhook 地址，填到环境变量 `WEBHOOK_URL`。飞书和钉钉的机器人如果开了关键词校验，把关键词设成「账号」，脚本推送的第一行里就有这个词。

### 3. 手动跑一次，记下现有内容

`export FEEDMCP_API_KEY=你的Key` 之后运行 `python watch.py`。第一次运行只把每个账号最近一页记进 `seen.json`，不会把旧内容当成新内容推出来。

### 4. 设成每天自动跑

Mac 和 Linux 用 crontab，Windows 用「任务计划程序」，每天 9 点跑一次。crontab 要加的那一行见下面的「定时运行」。

## 完整代码示例

```python
import json, os, pathlib, statistics
from datetime import datetime, timezone

import requests

API = "https://api.feedmcp.com/v1/"
HEADERS = {
    "Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}",
    "X-Max-Price": "0.06",  # 单次最多付多少，含备用线路
}
WEBHOOK = os.environ.get("WEBHOOK_URL")  # 群机器人的地址，不填就只打印

ACCOUNTS = [
    # 显示的名字, 接口路径, 账号 ID
    ("竞品A 抖音", "douyin/users/videos/list", "博主主页的sec_user_id"),
    ("竞品A 小红书", "xiaohongshu/users/notes/list", "24位用户ID"),
    ("竞品A 公众号", "wechat_mp/accounts/articles/list", "微信号或gh_开头的ID"),
    ("竞品A 视频号", "wechat_channels/users/videos/list", "https://weixin.qq.com/sph/任意一条视频"),
]

STATE = pathlib.Path("seen.json")  # 记住看过的内容，和脚本放在一起
seen = json.loads(STATE.read_text()) if STATE.exists() else {}
lines = []


def heat(x):
    m = x.get("metrics") or {}
    return m.get("views") or m.get("likes") or 0


def age(x):  # 发布了几天
    at = x.get("created_at")
    if not at:
        return 0
    return (datetime.now(timezone.utc) - datetime.fromisoformat(at.replace("Z", "+00:00"))).days


for name, path, uid in ACCOUNTS:
    r = requests.get(API + path, params={"id": uid}, headers=HEADERS, timeout=120)
    if not r.ok:
        lines.append(f"{name}：今天没查到（{r.status_code}），不收费")
        continue
    items = r.json()["data"]["items"]
    first_run = uid not in seen
    old = seen.setdefault(uid, {"new": [], "hot": []})
    typical = statistics.median(heat(x) for x in items) if items else 0
    for x in items:
        # 公众号按标题去重，其他平台按 ID
        key = x["title"] if x["platform"] == "wechat_mp" else x["id"]
        title = (x.get("title") or x.get("text") or "").replace("\n", " ")[:60]
        url = x.get("url") or ""
        # 3 天内发布、以前没见过的才算新内容
        is_new = key not in old["new"] and age(x) <= 3
        # 30 天内的作品，播放或点赞达到这个账号中位数的 3 倍，提醒一次
        is_hot = typical > 0 and heat(x) >= 3 * typical and key not in old["hot"] and age(x) <= 30
        if key not in old["new"]:
            old["new"].append(key)
        if is_hot:
            old["hot"].append(key)
        if first_run:
            continue  # 第一次只记录，不推送
        if is_new:
            lines.append(f"{name} 新发：{title} {url}")
        if is_hot:
            lines.append(f"{name} 数据突出：{title}（{heat(x)}，平时约 {typical:.0f}）{url}")
    if first_run:
        lines.append(f"{name}：已记下 {len(items)} 条，从下一次开始推送新内容")

STATE.write_text(json.dumps(seen, ensure_ascii=False, indent=1))
text = "\n".join(lines) or "今天没有更新"
print(text)
if WEBHOOK and lines:
    requests.post(WEBHOOK, json={"msg_type": "text", "content": {"text": "竞品账号更新\n" + text}}, timeout=20)
```

> **更省代码的方式**：也可以直接安装官方零依赖 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）调用 `client.call()`、`client.paginate()` 与跨平台 `client.search_posts()`，或在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) / [GitHub 194 接口单页速查](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md) 中直接查阅和试调参数。

## 费用估算

每天每个账号查一页，一个月 30 页：抖音、B 站和微博一个账号约 $0.09，小红书、公众号、视频号和快手约 $0.90。查一次收一页的钱，和当天有没有更新无关；没查到或出错不收费。更新不频繁的账号隔天查一次，费用减半。

| 平台 | 单价 | 一个账号一个月 | 10 个账号一个月 |
| --- | --- | --- | --- |
| 抖音 | $0.003/页 | $0.09 | $0.90 |
| 小红书 | $0.03/页 | $0.90 | $9.00 |
| 公众号 | $0.03/页 | $0.90 | $9.00 |
| 视频号 | $0.03/页 | $0.90 | $9.00 |
| B 站 | $0.003/页 | $0.09 | $0.90 |
| 微博 | $0.003/页 | $0.09 | $0.90 |
| 快手 | $0.03/页 | $0.90 | $9.00 |

公众号的主线路暂时不可用时会自动换备用线路，最高 $0.06/页；不想用就把脚本里的 `X-Max-Price` 改成 0.03。

## 定时运行

运行 `crontab -e`，加上这一行，把目录和两个值换成你的：

```bash
0 9 * * * cd /你的目录 && FEEDMCP_API_KEY=你的Key WEBHOOK_URL=机器人地址 python3 watch.py
```

## 各平台的账号 ID 在哪里找

| 平台 | 填什么 | 在哪里找 |
| --- | --- | --- |
| 抖音 | sec_user_id | 网页版主页链接 `/user/` 后面那一串。只知道名字时用[抖音账号搜索](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) |
| 小红书 | 24 位用户 ID | 网页版主页链接 `/user/profile/` 后面那一串 |
| 公众号 | 微信号或 `gh_` 开头的 ID | 公众号资料页里的「微信号」。只知道名称时用[微信账号搜索](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) |
| 视频号 | 任意一条视频的分享链接 | 微信里打开这个号的一条视频，分享，复制链接，`https://weixin.qq.com/sph/` 开头 |
| B 站 | UID | 主页 `space.bilibili.com/` 后面的数字 |
| 微博 | 用户 ID | 主页 `weibo.com/u/` 后面的数字 |
| 快手 | 数字用户 ID | 用[快手账号搜索](https://feedmcp.com/zh/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)按名字查一次 |

B 站、微博和快手的接口路径分别是 `bilibili/users/videos/list`、`weibo/users/posts/list` 和 `kuaishou/users/videos/list`，在名单里照样加一行就行。

## 不写代码的两种做法

**在 AI 助手里问**：把 [FeedMCP 的 MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)接进 Claude、Cursor 或 Codex，然后发这段话。助手支持定时任务的话，设成每天跑一次；也可以装现成的[竞品内容监测 Skill](https://feedmcp.com/zh/skills/competitor-monitoring/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

```text
用 FeedMCP 查下面这几个竞品账号最近发了什么：
- 抖音：<主页链接>
- 小红书：<主页链接>
- 公众号：<名称>
只看过去 24 小时的内容，列出标题、发布时间、点赞和链接；
再指出哪几条明显高于这个账号平时的数据，并猜一下原因。
开始前先告诉我大概要花多少钱，总花费不要超过 $0.20。
```

**用工作流工具搭**：n8n 和 Dify 的完整搭法见 [Dify 与 n8n 教程](https://feedmcp.com/zh/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。只想临时导出一次，用网页版的[抖音博主作品导出](https://feedmcp.com/zh/tools/douyin-creator-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)、[小红书博主笔记导出](https://feedmcp.com/zh/tools/xiaohongshu-creator-notes-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)、[视频号作品导出](https://feedmcp.com/zh/tools/wechat-channels-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)或[公众号文章导出](https://feedmcp.com/zh/tools/wechat-article-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 推送到钉钉或企业微信

脚本默认用飞书的消息格式。钉钉和企业微信的群机器人把最后一行的 `json=` 换成：

```python
json={"msgtype": "text", "text": {"content": "竞品账号更新\n" + text}}
```

## 常见问题

### 跑完这份教程大概要花多少钱？

每天每个账号查一页，一个月 30 页：抖音、B 站和微博一个账号约 $0.09，小红书、公众号、视频号和快手约 $0.90。查一次收一页的钱，和当天有没有更新无关；没查到或出错不收费。更新不频繁的账号隔天查一次，费用减半。

### 监控竞品账号需要登录抖音或小红书吗？会不会封号？

不需要登录，也不用提供 Cookie，所以和你自己的账号没有关系。脚本只读公开主页上的公开内容。

### 多久能发现一条新内容？

取决于多久跑一次。每天一次最省钱；要更快就把定时改成每小时，费用按次数增加，抖音一个账号每小时查一次，一个月约 $2.16。

### 为什么有时候旧作品也会出现在列表里？

博主置顶的旧作品会排在前面。脚本只把 3 天内发布、以前没见过的算新内容，所以置顶的旧作品不会被推送出来。

### 能顺便看竞品在投什么广告吗？

能查海外投放：Meta、Google、LinkedIn 和 TikTok 的公开广告库都有接口，做法见[跨平台竞品广告监控](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

### 没有代码基础，能在 AI 里直接完成同样的事吗？

可以。把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)装进 ChatGPT、Claude（支持 OAuth 免 Key 登录）、Cursor 或 Cherry Studio 后，用自然语言即可完成同样的查询与汇总。

## 更多指南

- [小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [抖音有 API 吗？用 Python 关键词搜视频、抓评论与查播放点赞（2026）](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [B 站有 API 吗？用 Python 搜视频、拉播放投币收藏与导出评论 CSV（2026）](https://feedmcp.com/zh/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [微博有 API 吗？用 Python 实时搜微博、抓评论与拉微博热搜榜（2026）](https://feedmcp.com/zh/guides/weibo-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [知乎有 API 吗？用 Python 搜问题回答、读回答全文与采集评论（2026）](https://feedmcp.com/zh/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [微信视频号有 API 吗？用 Python 定期跟踪账号作品、评论与直播回放（2026）](https://feedmcp.com/zh/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 Python 自动采集微信公众号历史文章、阅读点赞数与留言](https://feedmcp.com/zh/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [X（Twitter）按条计费省钱指南：如何以 $0.0005/条 搭建低成本监控流](https://feedmcp.com/zh/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [AI Agent 调用社媒数据 API 与 MCP 防花超：每个 Key 花费上限、单次限价、失败不扣费](https://feedmcp.com/zh/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [电商选品怎么每天批量看抖音和小红书的关键词热度与爆款数据？（2026）](https://feedmcp.com/zh/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [抖音星图 + 小红书蒲公英达人怎么放一张表筛选？粉丝、报价、互动率与粉丝画像 API（2026）](https://feedmcp.com/zh/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [消费品牌声量周报怎么用 API 自动生成？小红书、微博、公众号讨论量 + 微信指数（2026）](https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [YouTube API Python 教程（2026）：绕过 10,000 配额、提取视频字幕与楼中楼评论](https://feedmcp.com/zh/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [LinkedIn 公开数据与广告库 API Python 教程（2026）：免登录、免 Cookie 合规采集](https://feedmcp.com/zh/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Reddit API Python 教程（2026）：按次自助关键词搜索、版块热帖与评论监控](https://feedmcp.com/zh/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides

---

> 在线文档：[https://feedmcp.com/zh/guides/competitor-account-monitor/](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
