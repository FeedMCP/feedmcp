#!/usr/bin/env python3
"""微信视频号：按名称找视频号账号、拉取作品列表并导出评论 CSV（或直接按关键词搜视频）。

用法:
  export FEEDMCP_API_KEY="fmk_live_your_key"
  python3 07_wechat_channels_search_comments_csv.py --keyword "咖啡" --pages 2 --out channels_comments.csv
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from feedmcp import FeedMCPClient


def export_wechat_channels(
    keyword: str,
    max_pages: int = 2,
    out_path: str = "wechat_channels_comments.csv",
    client: FeedMCPClient | None = None,
) -> int:
    cli = client or FeedMCPClient()
    # 先用微信搜一搜找到视频号账号（拿到 v2_...@finder ID）
    acc_res = cli.call("wechat.accounts.search", {"keyword": keyword, "type": "channels"}, max_price="0.02")
    accounts = (acc_res.get("data") or {}).get("items") or []
    if not accounts:
        print("未搜到相关视频号账号。")
        return 0

    account = accounts[0]
    vid_res = cli.call("wechat_channels.users.videos.list", {"id": account["id"]}, max_price="0.02")
    videos = (vid_res.get("data") or {}).get("items") or []
    if not videos:
        print("该视频号暂无可读取作品。")
        return 0

    video = videos[0]
    vm = video.get("metrics") or {}
    rows = []
    for c in cli.iter_items(
        "wechat_channels.videos.comments.list",
        {"id": video["id"]},
        max_pages=max_pages,
        max_price="0.02",
    ):
        rows.append({
            "account_name": account.get("name") or "",
            "account_id": account.get("id") or "",
            "video_id": video["id"],
            "video_text": (video.get("text") or "")[:120].replace("\n", " "),
            "video_likes": vm.get("likes"),
            "comment_id": c.get("id") or "",
            "author": (c.get("author") or {}).get("name") or "",
            "likes": c.get("likes"),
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
    print(f"已导出 {len(rows)} 条视频号评论 -> {out}")
    return len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="微信视频号账号作品与评论导出 CSV")
    parser.add_argument("--keyword", default="咖啡", help="视频号名称关键词")
    parser.add_argument("--pages", type=int, default=2, help="最多拉取评论页数（每页 $0.02）")
    parser.add_argument("--out", default="wechat_channels_comments.csv", help="输出 CSV 文件路径")
    args = parser.parse_args()
    export_wechat_channels(args.keyword, args.pages, args.out)


if __name__ == "__main__":
    main()
