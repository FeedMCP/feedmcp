---
title: "1688 工厂档案 API：每次 $0.006 | FeedMCP"
description: "一家 1688 工厂的地址、成立时间、员工人数、厂房面积、产线和设备、年交易额、加工方式、起订量、认证和验厂、回头率、响应率、履约率、榜单名次和工商登记。 成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/alibaba1688/factories/get/"
---
[数据接口](../../../apis.md) / [1688](../../alibaba1688.md)


# 1688 工厂档案 API

一家 1688 工厂的地址、成立时间、员工人数、厂房面积、产线和设备、年交易额、加工方式、起订量、认证和验厂、回头率、响应率、履约率、榜单名次和工商登记。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/alibaba1688/factories/get` |
| ID | `alibaba1688.factories.get` |
| 价格 | **$0.006** / 次 |
| 返回 | 一个 店铺对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 只有在 1688 开通了工厂档案的卖家才有；员工、设备、产线这些是商家自己填的，没填的为 null 或空列表。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 卖家会员编号（1688 店铺资料返回的 id，一般以 b2b- 开头） |
| `url` | string | <span class="nw">二选一</span> | 带 memberId= 的店铺链接 |

## 返回字段

`data.item` 是一个「店铺」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 卖家会员编号，可以直接传给店铺商品和工厂档案接口 |
| `platform` | string | 平台：alibaba1688 |
| `url` | string \| null | 店铺链接 |
| `name` | string \| null | 店铺名 |
| `rating` | number \| null | 服务评分，满分 5 |
| `followers` | number \| null | 粉丝数（只有店铺资料） |
| `years` | number \| null | 开店年数 |
| `badges` | string[] | 平台给的标识，例如超级工厂、实力商家、源头旗舰、金牌制造 |
| `description` | string \| null | 工厂介绍 |
| `location` | string \| null | 所在城市 |
| `address` | string \| null | 详细地址 |
| `established_at` | string \| null | 成立日期 |
| `main_products` | string[] | 主营产品 |
| `employees` | string \| null | 员工人数，例如 101~200人 |
| `factory_area_m2` | number \| null | 厂房面积（平方米） |
| `production_lines` | number \| null | 产线数 |
| `equipment` | {name, model, brand, count}[] | 设备 |
| `processing_modes` | string[] | 加工方式，例如来图加工、来样加工 |
| `min_order` | string \| null | 起订量 |
| `annual_sales / monthly_output` | string \| null | 年交易额和月产量 |
| `own_brands / patent_count` | string[] / number | 自有品牌和专利数 |
| `certifications` | string[] | 资质证书 |
| `audits` | string[] | 第三方验厂，例如 sgs、tuv |
| `vat_invoice` | boolean \| null | 能不能开增值税专用发票 |
| `repurchase_rate / response_rate / fulfillment_rate` | number \| null | 回头率、响应率、履约率，0–1 |
| `rankings` | {name, rank}[] | 上了哪些榜、第几名 |
| `company` | object \| null | 工商登记：name、credit_code、registered_capital、type、established_at、address、business_scope |
| `images / videos` | string[] | 工厂照片和视频 |

## 什么时候扣费

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=alibaba1688.factories.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/alibaba1688/factories/get?id=b2b-221305055870519f50" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/alibaba1688/factories/get",
    params={"id": "b2b-221305055870519f50"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/alibaba1688/factories/get?id=b2b-221305055870519f50", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "alibaba1688.factories.get",
  "params": {
    "id": "b2b-221305055870519f50"
  },
  "max_price": "0.006"
}
```

## 返回示例

示例数据是虚构的，格式和真实返回一致。

```json
{
  "code": "ok",
  "request_id": "req_7Qm2kXb9TzLp",
  "data": {
    "item": {
      "id": "b2b-221305055870519f50",
      "platform": "alibaba1688",
      "url": "https://winport.m.1688.com/page/index.html?memberId=b2b-221305055870519f50",
      "name": "某某户外用品厂",
      "rating": 4,
      "followers": null,
      "years": 5,
      "badges": [
        "实力商家",
        "源头旗舰"
      ],
      "description": "专注户外保温杯，自主研发、生产和销售。",
      "location": "金华市",
      "address": "浙江省金华市某某工业区 1 号楼",
      "established_at": "2021-02-04",
      "main_products": [
        "保温杯",
        "运动水壶"
      ],
      "employees": "101~200人",
      "factory_area_m2": 3500,
      "production_lines": 6,
      "equipment": [
        {
          "name": "注塑机",
          "model": "MA1600",
          "brand": "某某",
          "count": 6
        }
      ],
      "processing_modes": [
        "来图加工",
        "来样加工"
      ],
      "min_order": "1000套",
      "annual_sales": "2000万以上",
      "monthly_output": "500万以上",
      "own_brands": [
        "小林户外"
      ],
      "patent_count": 6,
      "certifications": [
        "ISO 9001"
      ],
      "audits": [
        "sgs"
      ],
      "vat_invoice": true,
      "repurchase_rate": 0.44,
      "response_rate": 0.98,
      "fulfillment_rate": 1,
      "rankings": [
        {
          "name": "保温杯实力榜",
          "rank": 2
        }
      ],
      "company": {
        "name": "某某户外用品有限公司",
        "credit_code": "91330700MA00000000",
        "registered_capital": "200万元",
        "type": "有限责任公司",
        "established_at": "2021-02-04",
        "address": "浙江省金华市某某工业区 1 号",
        "business_scope": "户外用品的设计、生产和销售"
      },
      "images": [
        "https://cbu01.alicdn.com/img/f.jpg"
      ],
      "videos": []
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "alibaba1688.factories.get",
    "platform": "alibaba1688",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.006",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## 1688的其他接口

- [1688 商品搜索](https://feedmcp.com/zh/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.01
- [1688 商品详情](https://feedmcp.com/zh/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.01
- [1688 商品评价](https://feedmcp.com/zh/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 以图搜货](https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 店铺资料](https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [1688 店铺的商品](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 工厂搜索](https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 工厂的商品](https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0079

## 常见问题

### 1688 工厂档案接口多少钱？

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 /offer/ 后面的数字；也可以直接传商品链接。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `alibaba1688.factories.get`。

---

网页版: https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/alibaba1688/factories/get/](https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
