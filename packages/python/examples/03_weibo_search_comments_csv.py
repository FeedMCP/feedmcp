#!/usr/bin/env python3
"""微博：按关键词实时搜索博文，筛选有评论的帖子并导出评论 CSV（免 Cookie）。

用法:
  export FEEDMCP_API_KEY="fmk_live_your_key"
  python3 03_weibo_search_comments_csv.py --keyword "新能源汽车" --posts 3 --pages 2 --out weibo_comments.csv
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from feedmcp import FeedMCPClient


def export_weibo(
    keyword: str,
    max_posts: int = 3,
    max_pages: int = 2,
    out_path: str = "weibo_comments.csv",
    client: FeedMCPClient | None = None,
) -> int:
    cli = client or FeedMCPClient()
    search = cli.call("weibo.posts.search", {"keyword": keyword}, max_price="0.003")
    posts = (search.get("data") or {}).get("items") or []
    # 只对评论数 > 0 的博文拉取评论，避免空调用
    targets = [p for p in posts if ((p.get("metrics") or {}).get("comments") or 0) > 0][:max_posts]
    if not targets:
        targets = posts[:1]

    rows = []
    for post in targets:
        for c in cli.iter_items(
            "weibo.posts.comments.list",
            {"id": post["id"], "limit": 20},
            max_pages=max_pages,
            max_price="0.002",
        ):
            rows.append({
                "post_id": post["id"],
                "post_url": post.get("url") or "",
                "post_author": (post.get("author") or {}).get("name") or "",
                "post_text": (post.get("text") or "")[:120].replace("\n", " "),
                "comment_id": c.get("id") or "",
                "comment_author": (c.get("author") or {}).get("name") or "",
                "likes": c.get("likes"),
                "reply_count": c.get("reply_count"),
                "created_at": c.get("created_at") or "",
                "text": c.get("text") or "",
            })

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else ["post_id", "comment_id", "text"]
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"已导出 {len(rows)} 条微博评论 -> {out}")
    return len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="微博关键词搜索并导出评论 CSV")
    parser.add_argument("--keyword", default="新能源汽车", help="搜索关键词")
    parser.add_argument("--posts", type=int, default=3, help="最多拉取评论的博文数")
    parser.add_argument("--pages", type=int, default=2, help="每条博文最多拉取评论页数（每页 $0.002）")
    parser.add_argument("--out", default="weibo_comments.csv", help="输出 CSV 文件路径")
    args = parser.parse_args()
    export_weibo(args.keyword, args.posts, args.pages, args.out)


if __name__ == "__main__":
    main()
