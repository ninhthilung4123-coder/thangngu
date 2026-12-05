"""Bước 1: Lấy danh sách mọi coin đang giao dịch spot trên Binance.

Ra file: data/s1_binance.json
  {"fetched_at": ..., "assets": {"BTC": {"pairs": ["BTCUSDT", ...]}, ...}}
"""
import time

import config
from lib import http, store


def run(limit=None):
    data = None
    for url in config.BINANCE_URLS:
        try:
            data = http.get(url, params={"permissions": "SPOT"}, ttl_hours=6)
            print(f"   Lấy dữ liệu từ {url}")
            break
        except Exception as e:  # noqa: BLE001 - thử máy chủ dự phòng
            print(f"   ! Không lấy được từ {url}: {e}")
    if data is None:
        raise SystemExit("Không kết nối được Binance. Kiểm tra mạng hoặc VPN.")

    assets = {}
    for s in data.get("symbols", []):
        if s.get("status") != "TRADING":
            continue
        if s.get("quoteAsset") in config.QUOTE_ASSETS_IGNORE:
            continue
        base = s["baseAsset"]
        assets.setdefault(base, {"pairs": []})["pairs"].append(s["symbol"])

    names = sorted(assets)
    if limit:
        names = names[:limit]
        assets = {k: assets[k] for k in names}

    store.save("s1_binance", {"fetched_at": int(time.time()), "assets": assets})
    print(f"   => {len(assets)} coin đang giao dịch spot trên Binance")
    return assets
