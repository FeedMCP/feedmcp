#!/usr/bin/env python3
"""B站（哔哩哔哩）：按关键词搜索视频、取播放/投币/收藏数并导出评论 CSV（免 WBI 签名与 412）。

用法:
  export FEEDMCP_API_KEY="fmk_live_your_key"
  python3 04_bilibili_search_comments_csv.py --keyword "机械键盘测评" --pages 3 --out bilibili_comments.csv
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from feedmcp import FeedMCPClient


def export_bilibili(
    keyword: str,
    max_pages: int = 3,
    out_path: str = "bilibili_comments.csv",
    client: FeedMCPClient | None = None,
) -> int:
    cli = client or FeedMCPClient()
    search = cli.call("bilibili.videos.search", {"keyword": keyword, "sort": "plays"}, max_price="0.003")
    videos = (search.get("data") or {}).get("items") or []
    if not videos:
        print("未搜到相关 B 站视频。")
        return 0

    bvid = videos[0]["id"]
    detail = (cli.call("bilibili.videos.get", {"id": bvid}, max_price="0.002").get("data") or {}).get("item") or videos[0]
    m = detail.get("metrics") or {}

    rows = []
    for c in cli.iter_items("bilibili.videos.comments.list", {"id": bvid}, max_pages=max_pages, max_price="0.002"):
        rows.append({
            "bvid": bvid,
            "video_title": detail.get("title") or "",
            "video_url": detail.get("url") or f"https://www.bilibili.com/video/{bvid}",
            "views": m.get("views"),
            "likes": m.get("likes"),
            "coins": m.get("coins"),
            "favorites": m.get("favorites"),
            "danmaku": m.get("danmaku"),
            "comment_id": c.get("id") or "",
            "author": (c.get("author") or {}).get("name") or "",
            "comment_likes": c.get("likes"),
            "reply_count": c.get("reply_count"),
            "created_at": c.get("created_at") or "",
            "text": c.get("text") or "",
        })

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else ["bvid", "comment_id", "text"]
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"已导出 {len(rows)} 条 B 站评论 -> {out}")
    return len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="B 站视频搜索、互动数据与评论导出 CSV")
    parser.add_argument("--keyword", default="机械键盘测评", help="搜索关键词")
    parser.add_argument("--pages", type=int, default=3, help="最多拉取评论页数（每页 $0.002）")
    parser.add_argument("--out", default="bilibili_comments.csv", help="输出 CSV 文件路径")
    args = parser.parse_args()
    export_bilibili(args.keyword, args.pages, args.out)


if __name__ == "__main__":
    main()
