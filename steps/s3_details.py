"""Bước 3: Lấy chi tiết từng coin trên CoinGecko.

Mỗi coin lấy: có phải chuỗi riêng (layer-1) hay token ăn theo chuỗi khác,
nguồn cung tối đa, vốn hóa, trang chủ, whitepaper, GitHub, mô tả,
số commit 4 tuần gần nhất (CoinGecko tự thống kê).

Ra file: data/s3_details.json  {"bitcoin": {...}, ...}
"""
import config
from lib import http, store
from steps.s2_coingecko_map import _cg_headers


def _pick(d, *keys, default=None):
    for k in keys:
        if not isinstance(d, dict):
            return default
        d = d.get(k)
    return default if d is None else d


def fetch_one(cid):
    raw = http.get(f"{config.COINGECKO_BASE}/coins/{cid}",
                   params={"localization": "false", "tickers": "false", "market_data": "true",
                           "community_data": "false", "developer_data": "true", "sparkline": "false"},
                   headers=_cg_headers(), ttl_hours=24, allow_404=True)
    if raw is None:
        return None
    links = raw.get("links") or {}
    md = raw.get("market_data") or {}
    dev = raw.get("developer_data") or {}
    return {
        "id": cid,
        "name": raw.get("name"),
        "symbol": (raw.get("symbol") or "").upper(),
        "is_native": raw.get("asset_platform_id") in (None, ""),
        "platform": raw.get("asset_platform_id"),
        "categories": [c for c in (raw.get("categories") or []) if c],
        "market_cap_usd": _pick(md, "market_cap", "usd"),
        "market_cap_rank": raw.get("market_cap_rank"),
        "price_usd": _pick(md, "current_price", "usd"),
        "max_supply": md.get("max_supply"),
        "total_supply": md.get("total_supply"),
        "circulating_supply": md.get("circulating_supply"),
        "homepage": next((u for u in links.get("homepage") or [] if u), None),
        "whitepaper": links.get("whitepaper") or None,
        "github": [u for u in _pick(links, "repos_url", "github", default=[]) if u],
        "description": (_pick(raw, "description", "en", default="") or "")[: config.MAX_TEXT_CHARS],
        "commits_4w": dev.get("commit_count_4_weeks"),
        "genesis_date": raw.get("genesis_date"),
    }


def run():
    mapping = store.load("s2_map")
    old = store.load("s3_details", required=False) or {}
    ids = sorted({v["id"] for v in mapping.values() if v["id"]})
    out = {}
    for i, cid in enumerate(ids, 1):
        if cid in old and old[cid]:
            out[cid] = old[cid]
            continue
        try:
            out[cid] = fetch_one(cid)
        except Exception as e:  # noqa: BLE001 - một coin lỗi không làm dừng cả quy trình
            print(f"   ! Lỗi khi lấy {cid}: {e}")
            out[cid] = None
        if i % 10 == 0 or i == len(ids):
            print(f"   {i}/{len(ids)} coin")
            store.save("s3_details", out)  # lưu dần, lỡ dừng giữa chừng vẫn không mất
    store.save("s3_details", out)
    natives = sum(1 for d in out.values() if d and d["is_native"])
    print(f"   => {natives} chuỗi riêng (layer-1), {len(out) - natives} token/khác")
    return out
