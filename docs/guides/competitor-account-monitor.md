---
title: "How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn | FeedMCP"
description: "Check competitor accounts on TikTok, YouTube, Instagram, X and LinkedIn once a day and get new posts and breakout hits in Slack. Includes a runnable Python script; a TikTok, YouTube or X account costs about $0.09 a month."
canonical: "https://feedmcp.com/guides/competitor-account-monitor/"
---
[Guides](../guides.md)


# How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn

Put your competitors’ accounts in one list, check them once a day, and send only two things to your team channel: **new posts** and **posts doing far better than usual**. No platform login and no approved developer app. A TikTok, YouTube or X account costs about **$0.09 a month**, Instagram and LinkedIn about **$0.18**, and failed calls are free.

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [TikTok account videos](https://feedmcp.com/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/tiktok/users/videos/list` | $0.003 |
| [YouTube channel videos](https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/youtube/channels/videos/list` | $0.003 |
| [Instagram account posts](https://feedmcp.com/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/instagram/users/posts/list` | $0.006 |
| [X account posts](https://feedmcp.com/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/x/users/posts/list` | $0.003 |
| [LinkedIn company posts](https://feedmcp.com/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/linkedin/companies/posts/list` | $0.006 |

## Steps

### 1. List the accounts and get their IDs

Each platform uses a different kind of ID. The “Where to find each account ID” section below covers all five. Save the IDs once and reuse them every day.

### 2. Create an incoming webhook

In Slack, add an Incoming Webhook to the channel you want and put its address in the `WEBHOOK_URL` environment variable. Without it, the script only prints the result.

### 3. Run it once by hand

Set `FEEDMCP_API_KEY` and run `python watch.py`. The first run records the latest page of each account in `seen.json`, so old posts are not reported as new.

### 4. Schedule it

Use cron on macOS and Linux or Task Scheduler on Windows, and run it at 9:00 every day. The cron line is in the “Run it every day” section below.

## Complete code

```python
import json, os, pathlib, statistics
from datetime import datetime, timezone

import requests

API = "https://api.feedmcp.com/v1/"
HEADERS = {
    "Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}",
    "X-Max-Price": "0.006",  # the most a single call may cost
}
WEBHOOK = os.environ.get("WEBHOOK_URL")  # Slack incoming webhook; leave empty to only print

ACCOUNTS = [
    # label, endpoint path, account ID
    ("Competitor A on TikTok", "tiktok/users/videos/list", "username_without_at"),
    ("Competitor A on YouTube", "youtube/channels/videos/list", "UC_CHANNEL_ID"),
    ("Competitor A on Instagram", "instagram/users/posts/list", "username_without_at"),
    ("Competitor A on X", "x/users/posts/list", "username_without_at"),
    ("Competitor A on LinkedIn", "linkedin/companies/posts/list", "company-slug"),
]

STATE = pathlib.Path("seen.json")  # remembers what was already seen
seen = json.loads(STATE.read_text()) if STATE.exists() else {}
lines = []


def heat(x):
    m = x.get("metrics") or {}
    return m.get("views") or m.get("likes") or 0


def age(x):  # days since the post was published
    at = x.get("created_at")
    if not at:
        return 0
    return (datetime.now(timezone.utc) - datetime.fromisoformat(at.replace("Z", "+00:00"))).days


for name, path, uid in ACCOUNTS:
    r = requests.get(API + path, params={"id": uid}, headers=HEADERS, timeout=120)
    if not r.ok:
        lines.append(f"{name}: could not be checked today ({r.status_code}), not charged")
        continue
    items = r.json()["data"]["items"]
    first_run = uid not in seen
    old = seen.setdefault(uid, {"new": [], "hot": []})
    typical = statistics.median(heat(x) for x in items) if items else 0
    for x in items:
        # WeChat articles are matched by title, everything else by ID
        key = x["title"] if x["platform"] == "wechat_mp" else x["id"]
        title = (x.get("title") or x.get("text") or "").replace("\n", " ")[:60]
        url = x.get("url") or ""
        # new means published in the last 3 days and not seen before
        is_new = key not in old["new"] and age(x) <= 3
        # a post from the last 30 days at 3x the median views (or likes) is a breakout, reported once
        is_hot = typical > 0 and heat(x) >= 3 * typical and key not in old["hot"] and age(x) <= 30
        if key not in old["new"]:
            old["new"].append(key)
        if is_hot:
            old["hot"].append(key)
        if first_run:
            continue  # the first run only records
        if is_new:
            lines.append(f"{name} posted: {title} {url}")
        if is_hot:
            lines.append(f"{name} breakout: {title} ({heat(x)} vs. about {typical:.0f} normally) {url}")
    if first_run:
        lines.append(f"{name}: recorded {len(items)} posts, new ones are reported from the next run")

STATE.write_text(json.dumps(seen, ensure_ascii=False, indent=1))
text = "\n".join(lines) or "No updates today"
print(text)
if WEBHOOK and lines:
    requests.post(WEBHOOK, json={"text": "Competitor updates\n" + text}, timeout=20)
```

> **Prefer an SDK, MCP or Agent Skill?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) or TypeScript SDK (`npm install feedmcp`), connect the [4-tool OAuth MCP server](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) ([GitHub setup](https://github.com/FeedMCP/social-media-mcp)), install our [Agent Skills on skills.sh](https://skills.sh/feedmcp/skills), or inspect the [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json).

## Cost estimate

One page per account per day makes 30 pages a month: about $0.09 for a TikTok, YouTube or X account and $0.18 for Instagram or LinkedIn. You pay for each check whether or not there is a new post, and failed calls are free. Checking quiet accounts every other day halves the cost.

| Platform | Price | One account, one month | Ten accounts, one month |
| --- | --- | --- | --- |
| TikTok | $0.003/page | $0.09 | $0.90 |
| YouTube | $0.003/page | $0.09 | $0.90 |
| Instagram | $0.006/page | $0.18 | $1.80 |
| X | $0.003/page | $0.09 | $0.90 |
| LinkedIn | $0.006/page | $0.18 | $1.80 |

## Run it every day

Run `crontab -e` and add this line with your own folder, key and webhook:

```bash
0 9 * * * cd /your/folder && FEEDMCP_API_KEY=your_key WEBHOOK_URL=your_webhook python3 watch.py
```

## Where to find each account ID

| Platform | What to use | Where to find it |
| --- | --- | --- |
| TikTok | Username | The part after `@` in the profile address |
| YouTube | Channel ID starting with `UC` | On the channel page, open the description, then Share channel and Copy channel ID. By name, use [YouTube channel search](https://feedmcp.com/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) |
| Instagram | Username | The part after `instagram.com/` |
| X | Username | The part after `x.com/` |
| LinkedIn | Company slug | The part after `linkedin.com/company/` |

The script also works for accounts on Chinese platforms. Add a line with `douyin/users/videos/list`, `xiaohongshu/users/notes/list` or `wechat_mp/accounts/articles/list` and raise `X-Max-Price` to match the price of that endpoint.

## Without code

Connect the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) to Claude, Cursor or Codex and send this. If your assistant supports scheduled tasks, run it every morning. There is also a ready-made [competitor monitoring skill](https://feedmcp.com/skills/competitor-monitoring/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

```text
Use FeedMCP to check what these competitors posted in the last 24 hours:
- TikTok: @competitor
- YouTube: <channel link>
- Instagram: @competitor
- X: @competitor
List title, time, views or likes, and link. Then point out posts that are doing
clearly better than the account's usual numbers and suggest why.
Tell me the estimated cost first and stay under $0.05.
```

For n8n and Dify, see the [workflow integrations guide](https://feedmcp.com/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides). To read the audience reaction to a breakout post, paste its link into the [TikTok](https://feedmcp.com/tools/tiktok-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides), [YouTube](https://feedmcp.com/tools/youtube-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) or [Instagram](https://feedmcp.com/tools/instagram-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) comment exporter.

## Questions

### How much does it cost to run this guide?

One page per account per day makes 30 pages a month: about $0.09 for a TikTok, YouTube or X account and $0.18 for Instagram or LinkedIn. You pay for each check whether or not there is a new post, and failed calls are free. Checking quiet accounts every other day halves the cost.

### Do I need to log in to TikTok, Instagram or LinkedIn?

No. The script reads public posts on public profiles through one API key, so your own accounts and cookies are never involved.

### How quickly will I hear about a new post?

As often as you run it. Once a day is the cheapest. Hourly checks on one TikTok account cost about $2.16 a month.

### How does it decide that a post is a breakout?

It compares each post with the median of the account’s latest page, using views where the platform shows them and likes otherwise. Anything at three times the median or more is reported once. Change the `3` in the script to suit you.

### Can I track their ads as well?

Yes. Meta, Google, LinkedIn and TikTok ad libraries are covered in [Monitor competitor ads](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

### Can I do this without writing code?

Yes. Connect the [FeedMCP hosted MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) (`https://api.feedmcp.com/mcp`) in ChatGPT, Claude (OAuth 2.1 sign-in, no API key), Cursor or Codex and run the same workflow in plain English.

## More guides

- [YouTube Data API in Python (2026): Bypass the 100-Search Quota Wall, Pull Transcripts & Nested Replies](https://feedmcp.com/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [LinkedIn Public Data & Ad Library API in Python (2026): No Login, No Cookies, Commercial-Safe](https://feedmcp.com/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Reddit Data API in Python (2026): Self-Serve Keyword Search, Subreddit Rising Feeds & Comments](https://feedmcp.com/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Instagram Reels & TikTok Shop API in Python (2026): AI Transcripts, Hashtags & Verified Buyer Reviews](https://feedmcp.com/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Low-cost X (Twitter) monitoring with per-item pricing ($0.0005/item)](https://feedmcp.com/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Social Media Data API & MCP Cost Control for AI Agents: Per-Key Spend Caps, Failed Calls Free](https://feedmcp.com/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Xiaohongshu (RedNote) API in Python (2026): No Cookies](https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Douyin Have an API? Python Guide to Search Videos, Views & Comments (2026)](https://feedmcp.com/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Bilibili Have an API? Python Guide for Video Search, Coins, Favorites & Comments (2026)](https://feedmcp.com/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Weibo Have an API? Python Guide for Real-Time Search, Comments & Hot Search (2026)](https://feedmcp.com/guides/weibo-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Zhihu Have an API? Python Guide to Search Q&As, Read Full Answers & Comments (2026)](https://feedmcp.com/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays](https://feedmcp.com/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)](https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides

---

> Live page: [https://feedmcp.com/guides/competitor-account-monitor/](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
