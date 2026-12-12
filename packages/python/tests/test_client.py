import http.server
import importlib.util
import json
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from feedmcp import FeedMCPClient, FeedMCPError

EXAMPLES_DIR = Path(__file__).resolve().parent.parent / "examples"


class _Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        q = parse_qs(parsed.query)

        if path == "/v1/catalog/search":
            self._send(200, {"items": [{"id": "douyin.trends.list", "price": "0.002"}]})
            return

        if self.headers.get("Authorization") != "Bearer fmk_live_test":
            self._send(401, {"code": "unauthorized", "message": "Invalid key", "charged": False, "retry": "after_fix"})
            return

        if path == "/v1/search/posts":
            self._send(
                200,
                {
                    "code": "ok",
                    "data": {
                        "items": [
                            {
                                "id": "p1",
                                "platform": "weibo",
                                "type": "post",
                                "title": "",
                                "text": "瑞幸新品很好喝",
                                "author": {"id": "u1", "name": "网友A"},
                                "metrics": {"likes": 12, "comments": 3},
                                "created_at": "2026-12-12T00:00:00Z",
                                "url": "https://weibo.com/1",
                            }
                        ]
                    },
                    "meta": {"query": {k: v[0] for k, v in q.items()}},
                },
            )
            return

        if path == "/v1/douyin/trends/list":
            if self.headers.get("X-Max-Price") == "0.001":
                self._send(402, {"code": "price_above_max", "message": "Exceeds max", "charged": False, "retry": "after_fix"})
                return
            has_next = "cursor=p1" not in parsed.query
            self._send(
                200,
                {
                    "code": "ok",
                    "data": {"items": [{"title": "Trend 1"}, {"title": "Trend 2"}]},
                    "page": {"next_cursor": "p1" if has_next else None, "has_more": has_next},
                    "meta": {"billing": {"charged": True, "amount": "0.002", "currency": "USD"}},
                },
            )
            return

        if path.endswith("/search"):
            if path.startswith("/v1/wechat/accounts/search"):
                items = [{"id": "v2_demo@finder", "name": "咖啡研究所"}]
            elif path.startswith("/v1/zhihu/"):
                items = [{"id": "ans_1", "type": "answer", "title": "降噪耳机怎么选", "metrics": {"likes": 99}}]
            elif path.startswith("/v1/wechat_mp/"):
                items = [{"id": "art_1", "title": "AI Agent 观察", "url": "https://mp.weixin.qq.com/s/demo", "author": {"name": "科技号"}}]
            else:
                items = [
                    {
                        "id": "BV1demo123" if "bilibili" in path else "item_1",
                        "title": "示例标题",
                        "text": "示例正文",
                        "url": "https://example.com/1",
                        "author": {"id": "a1", "name": "作者1"},
                        "metrics": {"likes": 88, "comments": 5, "views": 1000, "coins": 42, "favorites": 30, "danmaku": 9},
                    }
                ]
            self._send(200, {"code": "ok", "data": {"items": items}, "page": {"next_cursor": None, "has_more": False}})
            return

        if path.endswith("/videos/list"):
            self._send(
                200,
                {
                    "code": "ok",
                    "data": {"items": [{"id": "1234567890", "text": "咖啡机实测", "metrics": {"likes": 55}}]},
                    "page": {"next_cursor": None, "has_more": False},
                },
            )
            return

        if path.endswith("/get"):
            self._send(
                200,
                {
                    "code": "ok",
                    "data": {
                        "item": {
                            "id": "BV1demo123",
                            "title": "示例详情标题",
                            "text": "详细内容",
                            "url": "https://example.com/detail",
                            "metrics": {"views": 1000, "likes": 88, "coins": 42, "favorites": 30, "danmaku": 9},
                        }
                    },
                },
            )
            return

        if path.endswith("/stats"):
            self._send(200, {"code": "ok", "data": {"item": {"reads": 12000, "likes": 345, "wows": 67, "shares": 89}}})
            return

        if path.endswith("/comments/list") or path.endswith("/replies/list"):
            self._send(
                200,
                {
                    "code": "ok",
                    "data": {
                        "items": [
                            {
                                "id": "c_1",
                                "text": "这条内容很实用",
                                "author": {"id": "u_1", "name": "用户1"},
                                "likes": 15,
                                "reply_count": 1 if path.endswith("/comments/list") else 0,
                                "created_at": "2026-12-12T01:00:00Z",
                            }
                        ]
                    },
                    "page": {"next_cursor": None, "has_more": False},
                },
            )
            return

        self._send(404, {"code": "unknown_endpoint", "message": "Not found", "charged": False})

    def _send(self, code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def _load_example(filename: str):
    path = EXAMPLES_DIR / filename
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


class FeedMCPClientTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def test_find_free_without_key(self):
        client = FeedMCPClient(api_key="", base_url=self.base_url)
        res = client.find("douyin")
        self.assertEqual(res["items"][0]["id"], "douyin.trends.list")

    def test_call_paginate_and_iter_items(self):
        client = FeedMCPClient(api_key="fmk_live_test", base_url=self.base_url)
        pages = list(client.paginate("douyin.trends.list", max_pages=5, max_price="0.002"))
        self.assertEqual(len(pages), 2)
        items = list(client.iter_items("douyin.trends.list", max_pages=5, max_items=3, max_price="0.002"))
        self.assertEqual(len(items), 3)
        self.assertEqual(items[0]["title"], "Trend 1")

    def test_structured_error(self):
        client = FeedMCPClient(api_key="fmk_live_test", base_url=self.base_url)
        with self.assertRaises(FeedMCPError) as ctx:
            client.call("douyin.trends.list", max_price="0.001")
        self.assertEqual(ctx.exception.code, "price_above_max")
        self.assertFalse(ctx.exception.charged)

    def test_search_posts_joins_platform_list(self):
        client = FeedMCPClient(api_key="fmk_live_test", base_url=self.base_url)
        res = client.search_posts("瑞幸", ["weibo", "douyin", "tiktok"], sort="latest")
        self.assertEqual(res["meta"]["query"], {"keyword": "瑞幸", "platforms": "weibo,douyin,tiktok", "sort": "latest"})

    def test_search_posts_group_and_no_empty_params(self):
        client = FeedMCPClient(api_key="fmk_live_test", base_url=self.base_url)
        res = client.search_posts("nike", "global")
        self.assertEqual(res["meta"]["query"], {"keyword": "nike", "platforms": "global"})

    def test_all_eight_examples_export_csv(self):
        client = FeedMCPClient(api_key="fmk_live_test", base_url=self.base_url)
        cases = [
            ("01_douyin_search_comments_csv.py", "export_douyin", ("露营",)),
            ("02_xiaohongshu_search_comments_csv.py", "export_xiaohongshu", ("防晒", 1, True)),
            ("03_weibo_search_comments_csv.py", "export_weibo", ("新能源",)),
            ("04_bilibili_search_comments_csv.py", "export_bilibili", ("键盘",)),
            ("05_zhihu_search_answers_comments_csv.py", "export_zhihu", ("耳机",)),
            ("06_wechat_mp_search_stats_csv.py", "export_wechat_mp", ("AI",)),
            ("07_wechat_channels_search_comments_csv.py", "export_wechat_channels", ("咖啡",)),
            ("08_cross_platform_monitoring_csv.py", "export_cross_platform", ("瑞幸",)),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for fname, fn_name, args in cases:
                mod = _load_example(fname)
                out_csv = str(Path(tmp) / f"{fname}.csv")
                count = getattr(mod, fn_name)(*args, out_path=out_csv, client=client)
                self.assertGreaterEqual(count, 1, msg=f"{fname} exported 0 rows")
                content = Path(out_csv).read_text(encoding="utf-8-sig")
                self.assertIn("这条内容很实用" if "08_" not in fname else "瑞幸新品很好喝", content)


if __name__ == "__main__":
    unittest.main()
