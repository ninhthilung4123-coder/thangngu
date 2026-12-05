"""Chạy thử toàn bộ quy trình bằng dữ liệu giả lập, không cần mạng.

Chạy:  python -m pytest tests -q
"""
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import config  # noqa: E402
import run  # noqa: E402
from lib import http  # noqa: E402

RECENT = (datetime.now(timezone.utc) - timedelta(days=5)).strftime("%Y-%m-%dT%H:%M:%SZ")
OLD = "2021-01-01T00:00:00Z"


def coin(cid, sym, native=True, max_supply=None, desc="", gh=None, home=None, commits=0):
    return {
        "id": cid, "symbol": sym.lower(), "name": cid.title(),
        "asset_platform_id": None if native else "ethereum",
        "categories": ["Layer 1 (L1)"] if native else ["DeFi"],
        "market_cap_rank": 10,
        "market_data": {"market_cap": {"usd": 1e9}, "current_price": {"usd": 1.0},
                        "max_supply": max_supply, "total_supply": max_supply or 5e9,
                        "circulating_supply": (max_supply or 5e9) / 2},
        "links": {"homepage": [home or f"https://{cid}.example", ""], "whitepaper": "",
                  "repos_url": {"github": gh or []}},
        "description": {"en": desc},
        "developer_data": {"commit_count_4_weeks": commits},
    }


COINS = {
    "bitcoin": coin("bitcoin", "BTC", max_supply=21e6, gh=["https://github.com/bitcoin/bitcoin"]),
    "near": coin("near", "NEAR", gh=["https://github.com/near/nearcore"]),
    "sui": coin("sui", "SUI", max_supply=10e9, gh=["https://github.com/MystenLabs/sui"]),
    "uniswap": coin("uniswap", "UNI", native=False, max_supply=1e9),
    "abc-chain": coin("abc-chain", "ABC", max_supply=1e9, gh=["https://github.com/abcchain"],
                      desc="ABC is a layer 1."),
    "dead-chain": coin("dead-chain", "DED", max_supply=1e9, gh=["https://github.com/deadorg/dead"],
                       desc="Quantum-safe future! Post-quantum ready."),
}


def fake_send(method, url, params=None, headers=None, json_body=None):
    params = params or {}

    def ok(obj):
        return 200, json.dumps(obj), {}

    if "exchangeInfo" in url:
        syms = [("BTC", "TRADING"), ("NEAR", "TRADING"), ("SUI", "TRADING"), ("UNI", "TRADING"),
                ("ABC", "TRADING"), ("DED", "TRADING"), ("FOO", "TRADING"), ("OLD", "BREAK")]
        return ok({"symbols": [{"symbol": s + "USDT", "status": st, "baseAsset": s, "quoteAsset": "USDT"}
                               for s, st in syms]})
    if url.endswith("/exchanges/binance/tickers"):
        if params.get("page") == 1:
            pairs = [("BTC", "bitcoin"), ("NEAR", "near"), ("SUI", "sui"), ("UNI", "uniswap"),
                     ("ABC", "abc-chain"), ("DED", "dead-chain")]
            return ok({"tickers": [{"base": b, "target": "USDT", "coin_id": c, "target_coin_id": "tether"}
                                   for b, c in pairs]})
        return ok({"tickers": []})
    if url.endswith("/coins/list"):
        return ok([{"id": "foo-a", "symbol": "foo"}, {"id": "foo-b", "symbol": "foo"}])
    if "/coins/" in url:
        cid = url.rsplit("/", 1)[1]
        return ok(COINS[cid]) if cid in COINS else (404, "{}", {})

    if "api.github.com" in url:
        if "/search/repositories" in url:
            items = []
            if "user:abcchain" in params.get("q", ""):
                items = [{"full_name": "abcchain/pq-sigs", "description": "SPHINCS+ post-quantum signatures",
                          "pushed_at": RECENT, "html_url": "https://github.com/abcchain/pq-sigs"}]
            return ok({"items": items})
        if url.endswith("/readme"):
            if "abcchain" in url:
                return 200, "ABC uses SLH-DSA (FIPS 205) hash-based signature and ML-DSA for accounts.", {}
            return 200, "Just a node.", {}
        if "/orgs/" in url or "/users/" in url:
            owner = url.split("/")[-2]
            pushed = OLD if owner == "deadorg" else RECENT
            return ok([{"name": "core", "full_name": f"{owner}/core", "fork": False, "archived": False,
                        "pushed_at": pushed, "stargazers_count": 100}])
        if "/repos/" in url:
            full = "/".join(url.split("/")[-2:])
            pushed = OLD if "deadorg" in url else RECENT
            return ok({"full_name": full, "pushed_at": pushed, "stargazers_count": 500})
    if "anthropic.com" in url:
        return ok({"content": [{"type": "text", "text": '{"status": "marketing_only", "hash_based": false, '
                                '"lattice": false, "agility": false, "algorithms": [], "evidence_quote": "Quantum-safe future", '
                                '"note_vi": "Chỉ quảng cáo chung chung.", "confidence": 0.8}'}]})
    # trang chủ
    return 200, "<html><head><script>var x='ml-dsa'</script></head><body><p>Welcome</p></body></html>", {}


@pytest.fixture()
def sandbox(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATA_DIR", tmp_path / "data")
    monkeypatch.setattr(config, "CACHE_DIR", tmp_path / "cache")
    monkeypatch.setattr(config, "OUTPUT_DIR", tmp_path / "out")
    monkeypatch.setattr(config, "MIN_INTERVAL", {})
    monkeypatch.setattr(config, "DEFAULT_INTERVAL", 0)
    monkeypatch.setattr(http, "_send", fake_send)
    return tmp_path


def test_full_pipeline(sandbox, monkeypatch):
    monkeypatch.setattr(config, "ANTHROPIC_API_KEY", "fake-key")
    run.main([])

    data = sandbox / "data"
    s1 = json.loads((data / "s1_binance.json").read_text())
    assert "OLD" not in s1["assets"] and "BTC" in s1["assets"]

    s2 = json.loads((data / "s2_map.json").read_text())
    assert s2["BTC"]["id"] == "bitcoin"
    assert s2["FOO"]["id"] is None and s2["FOO"]["candidates"] == ["foo-a", "foo-b"]

    s5 = json.loads((data / "s5_scan.json").read_text())
    assert "uniswap" not in s5                       # token không bị chấm
    assert s5["near"]["pq_status"] == "live"         # từ dữ liệu thủ công
    assert s5["abc-chain"]["pq_status"] == "signal_strong"
    assert s5["abc-chain"]["hash_based"] and s5["abc-chain"]["lattice"] and s5["abc-chain"]["multi_family"]
    assert s5["bitcoin"]["pq_status"] == "research"  # BIP-360 mới là bản nháp
    assert s5["bitcoin"]["pq_label"] == "Chỉ nghiên cứu / bản nháp"
    # chữ 'ml-dsa' trong <script> của trang chủ không được tính
    assert "ml-dsa" not in s5["bitcoin"]["keyword_hits"]

    s6 = json.loads((data / "s6_ai.json").read_text())
    assert s6["dead-chain"]["status"] == "marketing_only"
    assert "near" not in s6                          # đã có dữ liệu thủ công -> không tốn phí AI

    from openpyxl import load_workbook
    xlsx = next((sandbox / "out").glob("*.xlsx"))
    wb = load_workbook(xlsx)
    assert set(wb.sheetnames) >= {"Chuỗi riêng (L1)", "Token theo chuỗi", "Cần kiểm tra", "Hướng dẫn"}
    ws = wb["Chuỗi riêng (L1)"]
    headers = [c.value for c in ws[1]]
    rows = {r[headers.index("Mã")]: dict(zip(headers, r)) for r in ws.iter_rows(min_row=2, values_only=True)}
    assert rows["SUI"]["ĐẠT TẤT CẢ"] == "Có"         # đang thử + giới hạn + còn hoạt động
    assert rows["ABC"]["ĐẠT TẤT CẢ"] == "Có"
    assert rows["NEAR"]["ĐẠT TẤT CẢ"] == "Không"     # không giới hạn nguồn cung
    assert rows["DED"]["ĐẠT TẤT CẢ"] == "Không"      # chỉ quảng cáo + không còn hoạt động
    assert rows["DED"]["Còn hoạt động"] == "Không"
    assert rows["BTC"]["ĐẠT TẤT CẢ"] == "Không"      # chỉ nghiên cứu thì không đạt, dù khan hiếm + còn hoạt động
    first_two = [r[headers.index("Mã")] for r in ws.iter_rows(min_row=2, max_row=3, values_only=True)]
    assert set(first_two) == {"SUI", "ABC"}          # coin đạt chuẩn nằm trên cùng
    check = [r for r in wb["Cần kiểm tra"].iter_rows(min_row=2, values_only=True)]
    assert any(r[0] == "FOO" for r in check)


def test_rerun_uses_cache(sandbox, monkeypatch):
    run.main(["--to", "3"])
    calls = []

    def counting(*a, **k):
        calls.append(a[1])
        return fake_send(*a, **k)

    monkeypatch.setattr(http, "_send", counting)
    run.main(["--to", "3"])
    assert calls == []                               # lần 2 lấy hết từ cache


def test_retry_on_rate_limit(sandbox, monkeypatch):
    seq = iter([(429, "slow down", {"Retry-After": "0"}), (200, '{"ok": 1}', {})])
    monkeypatch.setattr(http, "_send", lambda *a, **k: next(seq))
    monkeypatch.setattr(http.time, "sleep", lambda s: None)
    assert http.get("https://api.coingecko.com/api/v3/ping") == {"ok": 1}


def test_parse_github_urls():
    from steps.s4_github import parse_github
    got = parse_github(["https://github.com/near/nearcore.git", "https://github.com/near/nearcore",
                        "https://github.com/MystenLabs", "not a url"])
    assert got == [("near", "nearcore"), ("MystenLabs", None)]


def test_known_pq_schema():
    """known_pq.json đúng mẫu: status hợp lệ, có tóm tắt, cờ kiểu bool, có nguồn."""
    from lib import store
    from steps.s5_scan import STATUS_LABEL
    from steps.s7_export import FILL, PQ_ORDER
    # Hai mục cũ chưa có nguồn trong đợt nghiên cứu 05/12/2026, cần bổ sung khi kiểm chứng.
    missing_sources_ok = {"starknet", "quantum-resistant-ledger"}
    known = {k: v for k, v in store.load_known().items() if not k.startswith("_")}
    assert known
    for cid, v in known.items():
        assert v["status"] in STATUS_LABEL, cid
        assert v["status"] in PQ_ORDER and v["status"] in FILL, cid
        assert v["summary"].strip(), cid
        for flag in ("hash_based", "lattice", "agility"):
            assert isinstance(v[flag], bool), (cid, flag)
        assert isinstance(v["sources"], list), cid
        assert all(u.startswith("https://") for u in v["sources"]), cid
        if cid not in missing_sources_ok:
            assert v["sources"], f"{cid} thiếu nguồn"


def test_research_status_never_passes():
    """Trạng thái 'research' có nhãn riêng, xếp sau 'roadmap' và không tính là đạt tiêu chí chống lượng tử."""
    from steps.s5_scan import score_coin
    from steps.s7_export import PQ_ORDER
    known = {"status": "research", "summary": "Bản nháp", "hash_based": False, "lattice": False,
             "agility": False, "sources": ["https://example.org"]}
    r = score_coin({"description": ""}, None, "", known)
    assert r["pq_status"] == "research" and r["pq_label"] == "Chỉ nghiên cứu / bản nháp"
    assert r["evidence"] == "Nghiên cứu thủ công"
    assert PQ_ORDER["roadmap"] < PQ_ORDER["research"] < PQ_ORDER["signal_weak"]
