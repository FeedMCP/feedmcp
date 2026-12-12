#!/usr/bin/env python3
"""小红书：按关键词搜索笔记并导出评论（含可选楼中楼回复）到 CSV（免 461 / 免 xsec_token）。

用法:
  export FEEDMCP_API_KEY="fmk_live_your_key"
  python3 02_xiaohongshu_search_comments_csv.py --keyword "敏感肌防晒" --pages 3 --out xhs_comments.csv
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from feedmcp import FeedMCPClient


def export_xiaohongshu(
    keyword: str,
    max_pages: int = 3,
    with_replies: bool = False,
    out_path: str = "xiaohongshu_comments.csv",
    client: FeedMCPClient | None = None,
) -> int:
    cli = client or FeedMCPClient()
    search = cli.call(
        "xiaohongshu.notes.search",
        {"keyword": keyword, "sort": "likes", "time": "week"},
        max_price="0.04",
    )
    notes = (search.get("data") or {}).get("items") or []
    if not notes:
        print("未搜到相关小红书笔记。")
        return 0

    note = notes[0]
    nm = note.get("metrics") or {}
    rows = []
    for c in cli.iter_items(
        "xiaohongshu.notes.comments.list",
        {"id": note["id"], "sort": "likes"},
        max_pages=max_pages,
        max_price="0.02",
    ):
        rows.append({
            "level": "一级评论",
            "note_id": note["id"],
            "note_title": note.get("title") or "",
            "note_url": note.get("url") or "",
            "note_likes": nm.get("likes"),
            "comment_id": c.get("id") or "",
            "parent_comment_id": "",
            "author": (c.get("author") or {}).get("name") or "",
            "likes": c.get("likes"),
            "reply_count": c.get("reply_count"),
            "created_at": c.get("created_at") or "",
            "text": c.get("text") or "",
        })
        if with_replies and (c.get("reply_count") or 0) > 0 and c.get("id"):
            for r in cli.iter_items(
                "xiaohongshu.notes.comments.replies.list",
                {"id": c["id"], "post_id": note["id"]},
                max_pages=1,
                max_price="0.02",
            ):
                rows.append({
                    "level": "二级回复",
                    "note_id": note["id"],
                    "note_title": note.get("title") or "",
                    "note_url": note.get("url") or "",
                    "note_likes": nm.get("likes"),
                    "comment_id": r.get("id") or "",
                    "parent_comment_id": c["id"],
                    "author": (r.get("author") or {}).get("name") or "",
                    "likes": r.get("likes"),
                    "reply_count": r.get("reply_count"),
                    "created_at": r.get("created_at") or "",
                    "text": r.get("text") or "",
                })

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else ["note_id", "comment_id", "text"]
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"已导出 {len(rows)} 条小红书评论 -> {out}")
    return len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="小红书关键词搜索笔记并导出评论 CSV")
    parser.add_argument("--keyword", default="敏感肌防晒", help="搜索关键词")
    parser.add_argument("--pages", type=int, default=3, help="最多拉取评论页数（每页 $0.02）")
    parser.add_argument("--with-replies", action="store_true", help="同时拉取有回复评论的二级楼中楼")
    parser.add_argument("--out", default="xiaohongshu_comments.csv", help="输出 CSV 文件路径")
    args = parser.parse_args()
    export_xiaohongshu(args.keyword, args.pages, args.with_replies, args.out)


if __name__ == "__main__":
    main()
