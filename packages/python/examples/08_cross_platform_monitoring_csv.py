#!/usr/bin/env python3
"""跨平台聚合监测：一次请求同时搜国内 8 个平台（微博/小红书/抖音/快手/B站/知乎/公众号/视频号）并导出 CSV。

用法:
  export FEEDMCP_API_KEY="fmk_live_your_key"
  python3 08_cross_platform_monitoring_csv.py --keyword "瑞幸咖啡" --platforms cn --out brand_monitor.csv
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from feedmcp import FeedMCPClient


def export_cross_platform(
    keyword: str,
    platforms: str = "cn",
    sort: str = "latest",
    out_path: str = "brand_monitor.csv",
    client: FeedMCPClient | None = None,
) -> int:
    cli = client or FeedMCPClient()
    res = cli.search_posts(keyword, platforms, sort=sort)
    items = (res.get("data") or {}).get("items") or []

    rows = []
    for p in items:
        m = p.get("metrics") or {}
        rows.append({
            "platform": p.get("platform") or "",
            "post_id": p.get("id") or "",
            "type": p.get("type") or "",
            "title": p.get("title") or "",
            "text": (p.get("text") or "").replace("\n", " "),
            "author": (p.get("author") or {}).get("name") or "",
            "likes": m.get("likes"),
            "comments": m.get("comments"),
            "shares": m.get("shares"),
            "views": m.get("views"),
            "created_at": p.get("created_at") or "",
            "url": p.get("url") or "",
        })

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else ["platform", "post_id", "title", "text", "url"]
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"已导出 {len(rows)} 条跨平台结果 -> {out}")
    return len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="一次请求跨平台关键词监测并导出 CSV")
    parser.add_argument("--keyword", default="瑞幸咖啡", help="品牌或话题关键词")
    parser.add_argument("--platforms", default="cn", help="平台组 (cn/global/all) 或逗号分隔平台名")
    parser.add_argument("--sort", default="latest", choices=["latest", "relevance"], help="排序方式")
    parser.add_argument("--out", default="brand_monitor.csv", help="输出 CSV 文件路径")
    args = parser.parse_args()
    export_cross_platform(args.keyword, args.platforms, args.sort, args.out)


if __name__ == "__main__":
    main()
