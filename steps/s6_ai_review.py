"""Bước 6 (tùy chọn): Nhờ AI đọc lại các đoạn văn có từ khóa và đánh giá.

Chỉ chạy khi có ANTHROPIC_API_KEY. Mặc định chỉ xét những coin mà bước 5
đánh dấu "Có dấu hiệu" (chưa có trong dữ liệu nghiên cứu thủ công), để tiết kiệm phí.

AI được dặn CHỈ dựa vào đoạn văn được đưa, không đoán. Dù vậy vẫn có thể sai,
nên cột kết quả AI chỉ để tham khảo, cần tự kiểm tra lại trước khi tin.

Ra file: data/s6_ai.json
"""
import json
import re

import config
from lib import http, store
from steps.s5_scan import fetch_homepage

PROMPT = """Bạn là chuyên gia mật mã blockchain. Dưới đây là các đoạn trích về dự án "{name}" ({symbol}),
lấy từ mô tả, README GitHub và trang chủ. CHỈ dựa vào các đoạn trích này, không dùng hiểu biết bên ngoài.
Nếu đoạn trích không đủ để kết luận, trả "unclear".

Hãy đánh giá mức chuẩn bị chống lượng tử của CHỮ KÝ / TÀI KHOẢN trên chuỗi này.
Trả về DUY NHẤT một JSON, không thêm chữ nào khác:
{{
  "status": "live" | "testnet" | "roadmap" | "marketing_only" | "none" | "unclear",
  "hash_based": true/false,
  "lattice": true/false,
  "agility": true/false,
  "algorithms": ["tên thuật toán được nhắc rõ"],
  "evidence_quote": "câu trích ngắn nhất chứng minh (dưới 25 từ)",
  "note_vi": "1 câu tiếng Việt giải thích",
  "confidence": 0.0-1.0
}}
"marketing_only" = chỉ nói chung chung kiểu "quantum-safe" mà không nêu thuật toán hay cách làm.

ĐOẠN TRÍCH:
{snippets}
"""


def snippets_around_keywords(texts, width=350, max_chars=config.AI_MAX_INPUT_CHARS):
    pattern = re.compile("|".join(re.escape(k) for k in config.PQ_KEYWORDS), re.I)
    chunks, total = [], 0
    for label, text in texts.items():
        for m in pattern.finditer(text or ""):
            a, b = max(0, m.start() - width), min(len(text), m.end() + width)
            chunk = f"[{label}] ...{text[a:b]}..."
            if total + len(chunk) > max_chars:
                return "\n\n".join(chunks)
            chunks.append(chunk)
            total += len(chunk)
    return "\n\n".join(chunks)


def ask_ai(prompt):
    resp = http.post(config.ANTHROPIC_URL,
                     headers={"x-api-key": config.ANTHROPIC_API_KEY,
                              "anthropic-version": "2023-06-01",
                              "content-type": "application/json"},
                     json_body={"model": config.AI_MODEL, "max_tokens": 600,
                                "messages": [{"role": "user", "content": prompt}]},
                     ttl_hours=24 * 30)
    text = "".join(b.get("text", "") for b in resp.get("content", []) if b.get("type") == "text")
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        raise ValueError(f"AI không trả JSON: {text[:200]}")
    return json.loads(m.group(0))


def run(review_all=False):
    if not config.ANTHROPIC_API_KEY:
        print("   Bỏ qua bước 6 vì chưa đặt ANTHROPIC_API_KEY.")
        return {}
    details = store.load("s3_details")
    github = store.load("s4_github", required=False) or {}
    scan = store.load("s5_scan")
    wanted = {"signal_strong", "signal_weak"} | ({"live", "testnet", "roadmap", "research"} if review_all else set())
    targets = [cid for cid, s in scan.items() if s["pq_status"] in wanted]
    out = store.load("s6_ai", required=False) or {}
    for i, cid in enumerate(targets, 1):
        if cid in out and "error" not in out[cid]:
            continue
        d = details[cid]
        texts = {
            "Mô tả": d.get("description") or "",
            "README": (github.get(cid) or {}).get("readme") or "",
            "Trang chủ": fetch_homepage(d.get("homepage")),
        }
        snips = snippets_around_keywords(texts)
        if not snips:
            out[cid] = {"status": "unclear", "note_vi": "Không tìm thấy đoạn văn có từ khóa.", "confidence": 0}
            continue
        try:
            out[cid] = ask_ai(PROMPT.format(name=d["name"], symbol=d["symbol"], snippets=snips))
        except Exception as e:  # noqa: BLE001
            print(f"   ! AI lỗi với {cid}: {str(e)[:120]}")
            out[cid] = {"error": str(e)[:200]}
        print(f"   {i}/{len(targets)} {d['symbol']}: {out[cid].get('status', 'lỗi')}")
        store.save("s6_ai", out)
    store.save("s6_ai", out)
    return out
