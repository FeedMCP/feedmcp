---
title: "WeChat Article Read Count Checker: Reads, Likes, Wows & Shares by URL | FeedMCP"
description: "Paste a WeChat Official Account article link to check reads, likes, wows, shares, saves and comments. No WeChat login, 2 free lookups a day, then $0.03 per article. Bulk export and API included."
canonical: "https://feedmcp.com/tools/wechat-article-reads/"
---
# WeChat Article Read Count Checker

Paste an article link to see its reads, likes, wows, shares, saves and comments. No WeChat login needed, and it works for any public account.

## What you get

| Metric | API field | What it tells you |
| --- | --- | --- |
| Reads | `reads` | Public read count, for comparing how far articles travelled |
| Likes | `likes` | Divide by reads for the like rate, useful when vetting accounts before a paid placement |
| Wows | `wows` | How willing readers are to recommend it to WeChat friends |
| Shares | `shares` | Times it was sent to friends, groups or Moments |
| Saves | `favorites` | Usually higher for guides and how-to articles |
| Comments | `comments` | Get the text with the [article comments API](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) |

## What it costs

Each network gets 2 free lookups a day on this page without login. After that you pay per call, with no subscription:

| Job | Usage | Cost |
| --- | --- | --- |
| 1 article | 1 call | $0.03 |
| 100 article links | 100 calls | $3.00 |
| Latest 50 articles of one account | 5 list pages + 50 calls | $1.65 |

At base prices; articles we can’t find are free. Automatic backup routes cost up to $0.05 per article and $0.06 per list page.

## Check a list of article links

Save the article links in `links.txt`, one per line. The script writes `wechat-reads.csv`, which opens in Excel.

```python
import csv, os, requests

API = "https://api.feedmcp.com/v1/wechat_mp/articles/stats"
HEADERS = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}
FIELDS = ["reads", "likes", "wows", "shares", "favorites", "comments"]

with open("links.txt", encoding="utf-8") as f:
    links = [line.strip() for line in f if line.strip()]

with open("wechat-reads.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["url", *FIELDS])
    for url in links:
        r = requests.get(API, params={"url": url}, headers=HEADERS, timeout=60)
        if r.status_code in (401, 402):
            raise SystemExit(r.text)
        if not r.ok:
            print("skipped, not charged:", url, r.status_code)
            continue
        item = r.json()["data"]["item"]
        writer.writerow([url, *(item[k] for k in FIELDS)])
```

## API endpoints

- [WeChat article stats API](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools): $0.03 per article
- [WeChat article comments API](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools): $0.03 per page
- [WeChat account articles API](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools): $0.03 per page

## FAQ

### Can I check read counts of someone else’s WeChat article without logging in to WeChat?

Yes. Paste the mp.weixin.qq.com link of any public article. You don’t need to scan a WeChat code or manage the account.

### How much does a lookup cost?

Without login, each network gets 2 free lookups a day, and repeat lookups of the same article within 24 hours don’t count. After that it costs $0.03 per article (up to $0.05 on an automatic backup route). Articles we can’t find are free, and there is no subscription. New accounts get $0.10, enough for 3 lookups at the base price.

### How do I check dozens or hundreds of articles at once?

For every article of one account, enter the account name in step 2 and export to Excel in the console. For a list of links from different accounts, use the Python script on this page. 100 articles cost about $3.00.

### Can I read the comments too?

Yes. This page shows the number of featured comments. The article comments API returns the text, time, commenter name and likes for $0.03 a page.

### How do I track how an article’s reads grow?

Each lookup returns the numbers at that moment. Check again at intervals and store the results by time to see the growth. A scheduled n8n or Dify workflow can do this every day.

---

HTML version: https://feedmcp.com/tools/wechat-article-reads/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools

---

> Live page: [https://feedmcp.com/tools/wechat-article-reads/](https://feedmcp.com/tools/wechat-article-reads/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
