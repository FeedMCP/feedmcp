#!/usr/bin/env python3
"""微信公众号：按关键词搜索文章、获取阅读/点赞/在看数据并导出精选留言 CSV。

用法:
  export FEEDMCP_API_KEY="fmk_live_your_key"
  python3 06_wechat_mp_search_stats_csv.py --keyword "AI Agent" --pages 2 --out wechat_mp_comments.csv
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from feedmcp import FeedMCPClient


def export_wechat_mp(
    keyword: str,
    max_pages: int = 2,
    out_path: str = "wechat_mp_comments.csv",
    client: FeedMCPClient | None = None,
) -> int:
    cli = client or FeedMCPClient()
    search = cli.call("wechat_mp.articles.search", {"keyword": keyword, "sort": "hot"}, max_price="0.02")
    articles = (search.get("data") or {}).get("items") or []
    if not articles:
        print("未搜到相关公众号文章。")
        return 0

    article = articles[0]
    url = article.get("url") or ""
    stats = (cli.call("wechat_mp.articles.stats", {"url": url}, max_price="0.02").get("data") or {}).get("item") or {}

    rows = []
    for c in cli.iter_items("wechat_mp.articles.comments.list", {"url": url}, max_pages=max_pages, max_price="0.02"):
        rows.append({
            "article_title": article.get("title") or "",
            "article_url": url,
            "account_name": (article.get("author") or {}).get("name") or "",
            "reads": stats.get("reads"),
            "likes": stats.get("likes"),
            "wows": stats.get("wows"),
            "shares": stats.get("shares"),
            "comment_id": c.get("id") or "",
            "author": (c.get("author") or {}).get("name") or "",
            "comment_likes": c.get("likes"),
            "reply_count": c.get("reply_count"),
            "created_at": c.get("created_at") or "",
            "text": c.get("text") or "",
        })

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else ["article_title", "article_url", "comment_id", "text"]
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"已导出 {len(rows)} 条公众号精选留言 -> {out}")
    return len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="微信公众号文章搜索、阅读数与精选留言导出 CSV")
    parser.add_argument("--keyword", default="AI Agent", help="搜索关键词")
    parser.add_argument("--pages", type=int, default=2, help="最多拉取留言页数（每页 $0.02）")
    parser.add_argument("--out", default="wechat_mp_comments.csv", help="输出 CSV 文件路径")
    args = parser.parse_args()
    export_wechat_mp(args.keyword, args.pages, args.out)


if __name__ == "__main__":
    main()
