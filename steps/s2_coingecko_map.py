"""Bước 2: Ghép mỗi mã coin trên Binance với ID trên CoinGecko.

Nhiều coin trùng ký hiệu (ví dụ nhiều đồng cùng tên "ONE"), nên ưu tiên lấy ID
từ chính danh sách cặp giao dịch Binance mà CoinGecko theo dõi. Coin nào không
ghép được theo cách đó thì dò theo ký hiệu và đánh dấu "cần kiểm tra".

Ra file: data/s2_map.json
  {"BTC": {"id": "bitcoin", "method": "ticker"}, "XYZ": {"id": null, "candidates": [...]}}
"""
import config
from lib import http, store


def _cg_headers():
    return {"x-cg-demo-api-key": config.COINGECKO_API_KEY} if config.COINGECKO_API_KEY else {}


def _ids_from_binance_tickers():
    found = {}
    page = 1
    while page <= 60:
        data = http.get(f"{config.COINGECKO_BASE}/exchanges/binance/tickers",
                        params={"page": page}, headers=_cg_headers(), ttl_hours=12)
        tickers = data.get("tickers", []) if data else []
        if not tickers:
            break
        for t in tickers:
            for sym_key, id_key in (("base", "coin_id"), ("target", "target_coin_id")):
                sym, cid = (t.get(sym_key) or "").upper(), t.get(id_key)
                if sym and cid:
                    found.setdefault(sym, set()).add(cid)
        print(f"   Trang {page}: {len(tickers)} cặp")
        page += 1
    return found


def run():
    assets = store.load("s1_binance")["assets"]
    from_tickers = _ids_from_binance_tickers()

    coin_list = None
    mapping = {}
    for sym in sorted(assets):
        ids = from_tickers.get(sym.upper(), set())
        if len(ids) == 1:
            mapping[sym] = {"id": next(iter(ids)), "method": "ticker"}
            continue
        if coin_list is None:
            coin_list = http.get(f"{config.COINGECKO_BASE}/coins/list",
                                 headers=_cg_headers(), ttl_hours=24)
        candidates = sorted(ids) or [c["id"] for c in coin_list if c["symbol"].upper() == sym.upper()]
        if len(candidates) == 1:
            mapping[sym] = {"id": candidates[0], "method": "symbol"}
        else:
            mapping[sym] = {"id": None, "method": "ambiguous", "candidates": candidates[:15]}

    store.save("s2_map", mapping)
    ok = sum(1 for v in mapping.values() if v["id"])
    print(f"   => Ghép được {ok}/{len(mapping)} coin. "
          f"{len(mapping) - ok} coin trùng tên/không rõ, ghi trong sheet 'Cần kiểm tra'.")
    return mapping
