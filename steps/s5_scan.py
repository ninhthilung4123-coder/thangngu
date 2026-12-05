"""Bước 5: Chấm mức chuẩn bị chống lượng tử.

Hai nguồn:
  1. known_pq.json: kết quả nghiên cứu thủ công (đáng tin nhất, ưu tiên).
  2. Quét từ khóa trong mô tả CoinGecko, README GitHub, tên repo, trang chủ.

Quét từ khóa chỉ cho biết dự án CÓ NHẮC tới chống lượng tử, không chứng minh
là đã làm thật. Kết quả "Có dấu hiệu" cần kiểm tra lại bằng tay hoặc bước 6.

Ra file: data/s5_scan.json
"""
import re
from html.parser import HTMLParser

import config
from lib import http, store

STATUS_LABEL = {
    "live": "Đã chạy mạng chính",
    "testnet": "Đang thử / sắp ra",
    "roadmap": "Mới có lộ trình",
    "research": "Chỉ nghiên cứu / bản nháp",
}


class _TextOnly(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts, self._skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript"):
            self._skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript") and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if not self._skip:
            self.parts.append(data)


def html_to_text(html):
    p = _TextOnly()
    try:
        p.feed(html)
    except Exception:  # noqa: BLE001 - HTML lỗi thì lấy được bao nhiêu hay bấy nhiêu
        pass
    return re.sub(r"\s+", " ", " ".join(p.parts))


def fetch_homepage(url):
    if not url:
        return ""
    try:
        html = http.get(url, parse_json=False, ttl_hours=72, allow_404=True,
                        headers={"Accept": "text/html"}) or ""
        return html_to_text(html)[: config.MAX_TEXT_CHARS]
    except Exception as e:  # noqa: BLE001
        print(f"   ! Không đọc được trang chủ {url}: {str(e)[:80]}")
        return ""


def keyword_hits(text):
    low = text.lower()
    hits = {}
    for kw, w in config.PQ_KEYWORDS.items():
        n = low.count(kw)
        if n:
            hits[kw] = n
    score = sum(config.PQ_KEYWORDS[k] * min(n, 3) for k, n in hits.items())
    return hits, score


def _has_any(text, terms):
    low = text.lower()
    return any(t in low for t in terms)


def score_coin(detail, gh, homepage_text, known):
    sources = {
        "Mô tả CoinGecko": detail.get("description") or "",
        "README GitHub": (gh or {}).get("readme") or "",
        "Repo có chữ quantum": " ".join(f"{r['name']} {r['desc']}" for r in (gh or {}).get("quantum_repos", [])),
        "Trang chủ": homepage_text or "",
    }
    all_text = "\n".join(sources.values())
    hits, score = keyword_hits(all_text)
    where = [name for name, txt in sources.items() if keyword_hits(txt)[1] > 0]

    result = {
        "keyword_score": score,
        "keyword_hits": hits,
        "found_in": where,
        "hash_based": _has_any(all_text, config.HASH_BASED_TERMS),
        "lattice": _has_any(all_text, config.LATTICE_TERMS),
        "agility": _has_any(all_text, config.AGILITY_TERMS),
        "quantum_repos": [r["url"] for r in (gh or {}).get("quantum_repos", [])][:5],
    }

    if known:
        result.update({
            "pq_status": known["status"],
            "pq_label": STATUS_LABEL.get(known["status"], known["status"]),
            "evidence": "Nghiên cứu thủ công",
            "summary": known.get("summary", ""),
            "sources": known.get("sources", []),
            "hash_based": known.get("hash_based", result["hash_based"]),
            "lattice": known.get("lattice", result["lattice"]),
            "agility": known.get("agility", result["agility"]),
        })
    else:
        specific = any(config.PQ_KEYWORDS[k] >= 3 for k in hits)
        if score >= 6 and specific:
            status, label = "signal_strong", "Có dấu hiệu mạnh (cần kiểm tra)"
        elif score >= 2:
            status, label = "signal_weak", "Có nhắc tới (cần kiểm tra)"
        else:
            status, label = "none", "Chưa thấy"
        result.update({"pq_status": status, "pq_label": label, "evidence": "Quét từ khóa",
                       "summary": "", "sources": []})
    result["multi_family"] = bool(result["hash_based"] and result["lattice"])
    return result


def run(all_tokens=False, skip_homepage=False):
    details = store.load("s3_details")
    github = store.load("s4_github", required=False) or {}
    known = {k: v for k, v in store.load_known().items() if not k.startswith("_")}
    out = {}
    targets = [d for d in details.values() if d and (all_tokens or d["is_native"])]
    for i, d in enumerate(targets, 1):
        hp = "" if skip_homepage else fetch_homepage(d.get("homepage"))
        out[d["id"]] = score_coin(d, github.get(d["id"]), hp, known.get(d["id"]))
        if i % 10 == 0 or i == len(targets):
            print(f"   {i}/{len(targets)} dự án")
    store.save("s5_scan", out)
    counts = {}
    for v in out.values():
        counts[v["pq_label"]] = counts.get(v["pq_label"], 0) + 1
    for label, n in sorted(counts.items(), key=lambda x: -x[1]):
        print(f"   - {label}: {n}")
    return out
