#!/usr/bin/env python3
"""知乎：按关键词搜索高赞回答、拉取回答全文并导出评论 CSV。

用法:
  export FEEDMCP_API_KEY="fmk_live_your_key"
  python3 05_zhihu_search_answers_comments_csv.py --keyword "降噪耳机值不值得买" --pages 3 --out zhihu_comments.csv
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from feedmcp import FeedMCPClient


def export_zhihu(
    keyword: str,
    max_pages: int = 3,
    out_path: str = "zhihu_comments.csv",
    client: FeedMCPClient | None = None,
) -> int:
    cli = client or FeedMCPClient()
    search = cli.call("zhihu.posts.search", {"keyword": keyword}, max_price="0.002")
    hits = (search.get("data") or {}).get("items") or []
    answers = [x for x in hits if x.get("type") == "answer"] or hits
    if not answers:
        print("未搜到相关知乎回答。")
        return 0

    answer_id = answers[0]["id"]
    detail = (cli.call("zhihu.answers.get", {"id": answer_id}, max_price="0.002").get("data") or {}).get("item") or answers[0]
    m = detail.get("metrics") or {}

    rows = []
    for c in cli.iter_items(
        "zhihu.answers.comments.list",
        {"id": answer_id, "limit": 20},
        max_pages=max_pages,
        max_price="0.002",
    ):
        rows.append({
            "answer_id": answer_id,
            "question_title": detail.get("title") or "",
            "answer_url": detail.get("url") or "",
            "answer_likes": m.get("likes"),
            "answer_excerpt": (detail.get("text") or "")[:200].replace("\n", " "),
            "comment_id": c.get("id") or "",
            "author": (c.get("author") or {}).get("name") or "",
            "comment_likes": c.get("likes"),
            "reply_count": c.get("reply_count"),
            "created_at": c.get("created_at") or "",
            "text": c.get("text") or "",
        })

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else ["answer_id", "comment_id", "text"]
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"已导出 {len(rows)} 条知乎评论 -> {out}")
    return len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="知乎搜索回答并导出评论 CSV")
    parser.add_argument("--keyword", default="降噪耳机值不值得买", help="搜索关键词")
    parser.add_argument("--pages", type=int, default=3, help="最多拉取评论页数（每页 $0.002）")
    parser.add_argument("--out", default="zhihu_comments.csv", help="输出 CSV 文件路径")
    args = parser.parse_args()
    export_zhihu(args.keyword, args.pages, args.out)


if __name__ == "__main__":
    main()
