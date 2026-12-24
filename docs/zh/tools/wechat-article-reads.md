---
title: "公众号文章阅读数查询：贴链接查阅读、点赞、在看和精选留言数，可批量 | FeedMCP"
description: "贴公众号文章链接，在线查阅读数、点赞、在看、分享、收藏和精选留言数，不用登录微信，每天免费查 2 次。支持按公众号或链接清单批量查，每篇 $0.03，也有 API。"
canonical: "https://feedmcp.com/zh/tools/wechat-article-reads/"
---
# 公众号文章阅读数查询

贴上文章链接，查阅读、点赞、在看、分享、收藏和精选留言数。不用登录微信，别人公众号的文章也能查。

## 能查到哪些数据

| 数据 | 接口字段 | 怎么用 |
| --- | --- | --- |
| 阅读数 | `reads` | 文章的公开阅读数，比较不同文章的传播量 |
| 点赞数 | `likes` | 除以阅读数得到点赞率，投放前对比同类公众号 |
| 在看数 | `wows` | 读者愿意推荐给微信好友的程度 |
| 分享数 | `shares` | 转发给好友、群和朋友圈的次数 |
| 收藏数 | `favorites` | 干货、教程类文章通常更高 |
| 精选留言数 | `comments` | 留言原文用[公众号文章留言接口](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)取 |

## 查阅读数要多少钱

在网页上不登录每个网络每天免费查 2 次。之后按次付费，没有月费：

| 要查什么 | 用量 | 费用 |
| --- | --- | --- |
| 查 1 篇文章 | 1 次 | $0.03 |
| 查 100 个文章链接 | 100 次 | $3.00 |
| 查一个公众号最近 50 篇 | 历史文章 5 页 + 50 次 | $1.65 |

按基础价计算，没查到不收费。自动走备用线路时，阅读数每篇最高 $0.05，历史文章每页最高 $0.06。

## 批量查一批文章链接

把文章链接一行一个存成 `links.txt`，运行后得到 `wechat-reads.csv`，用 Excel 直接打开。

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

## 相关接口

- [公众号文章阅读数 API](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)：$0.03/篇
- [公众号文章留言 API](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)：$0.03/页
- [公众号历史文章列表 API](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)：$0.03/页

## 常见问题

### 不登录微信能查别人公众号文章的阅读数吗？

能。公开发布的公众号文章，贴上 mp.weixin.qq.com 开头的链接就能查，不用微信扫码，也不用是这个公众号的管理员。

### 查一次多少钱？

不登录每个网络每天免费查 2 次，24 小时内重复查同一篇不计次数。之后登录按篇付费，每篇 $0.03（自动走备用线路时最高 $0.05），没查到不收费，没有月费。注册送 $0.10，按基础价可以试 3 篇。

### 怎么批量查几十篇、几百篇文章的阅读数？

查同一个公众号的所有文章，在本页第 2 步填公众号名称，到控制台导出 Excel。查一批来自不同公众号的链接，用本页的 Python 脚本，结果存成一张表。100 篇约 $3.00。

### 能看到留言的内容吗？

能。本页给出精选留言的条数，留言原文用公众号文章留言接口取，每页 $0.03，返回留言内容、时间、留言者昵称和点赞数。

### 怎么看一篇文章的阅读数涨了多少？

每次查到的都是当时的数据。隔一段时间查一次，把结果按时间存成表，就能看出涨势。可以用 n8n 或 Dify 的定时任务每天自动查。

---

网页版: https://feedmcp.com/zh/tools/wechat-article-reads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools

---

> 在线文档：[https://feedmcp.com/zh/tools/wechat-article-reads/](https://feedmcp.com/zh/tools/wechat-article-reads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
