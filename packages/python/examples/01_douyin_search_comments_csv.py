#!/usr/bin/env python3
"""抖音：按关键词搜索视频并导出评论 CSV（免 a_bogus / 免 Cookie）。

用法:
  export FEEDMCP_API_KEY="fmk_live_your_key"
  python3 01_douyin_search_comments_csv.py --keyword "露营帐篷" --pages 3 --out douyin_comments.csv
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from feedmcp import FeedMCPClient


def export_douyin(keyword: str, max_pages: int = 3, out_path: str = "douyin_comments.csv", client: FeedMCPClient | None = None) -> int:
    cli = client or FeedMCPClient()
    search = cli.call("douyin.videos.search", {"keyword": keyword, "sort": "likes"}, max_price="0.02")
    videos = (search.get("data") or {}).get("items") or []
    if not videos:
        print("未搜到相关抖音视频。")
        return 0

    video = videos[0]
    vm = video.get("metrics") or {}
    rows = []
    for c in cli.iter_items(
        "douyin.videos.comments.list",
        {"id": video["id"], "limit": 20},
        max_pages=max_pages,
        max_price="0.002",
    ):
        rows.append({
            "video_id": video["id"],
            "video_url": video.get("url") or "",
            "video_text": (video.get("text") or video.get("title") or "").replace("\n", " "),
            "video_author": (video.get("author") or {}).get("name") or "",
            "video_likes": vm.get("likes"),
            "video_comments": vm.get("comments"),
            "comment_id": c.get("id") or "",
            "comment_author": (c.get("author") or {}).get("name") or "",
            "comment_likes": c.get("likes"),
            "reply_count": c.get("reply_count"),
            "created_at": c.get("created_at") or "",
            "text": c.get("text") or "",
        })

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else ["video_id", "comment_id", "text"]
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"已导出 {len(rows)} 条抖音评论 -> {out}")
    return len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="抖音关键词搜索视频并导出评论 CSV")
    parser.add_argument("--keyword", default="露营帐篷", help="搜索关键词")
    parser.add_argument("--pages", type=int, default=3, help="最多拉取评论页数（每页 $0.002）")
    parser.add_argument("--out", default="douyin_comments.csv", help="输出 CSV 文件路径")
    args = parser.parse_args()
    export_douyin(args.keyword, args.pages, args.out)


if __name__ == "__main__":
    main()
