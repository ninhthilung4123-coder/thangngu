"""Bước 7: Gộp kết quả các bước và xuất ra Excel + CSV.

Ra file: output/nghien_cuu_coin_<ngày>.xlsx và .csv
"""
import csv
import time

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

import config
from lib import store

PQ_ORDER = {"live": 0, "testnet": 1, "signal_strong": 2, "roadmap": 3, "research": 4,
            "signal_weak": 5, "none": 6}
FILL = {
    "live": "C6EFCE", "testnet": "E2F0D9", "signal_strong": "FFF2CC",
    "roadmap": "FCE4D6", "research": "FDF0E9", "signal_weak": "FFF9E6", "none": "FFFFFF",
}
YES, NO = "Có", "Không"


def _yn(v):
    return YES if v else NO


def is_active(gh, detail):
    days = (gh or {}).get("days_since_push")
    if days is not None and days <= config.ACTIVE_DAYS:
        return True
    return bool(detail.get("commits_4w"))


def is_capped(detail):
    return bool(detail.get("max_supply"))


def build_rows():
    assets = store.load("s1_binance")["assets"]
    mapping = store.load("s2_map")
    details = store.load("s3_details")
    github = store.load("s4_github", required=False) or {}
    scan = store.load("s5_scan", required=False) or {}
    ai = store.load("s6_ai", required=False) or {}

    sym_by_id = {}
    for sym, m in mapping.items():
        if m["id"]:
            sym_by_id.setdefault(m["id"], []).append(sym)

    natives, tokens, check = [], [], []
    for sym, m in sorted(mapping.items()):
        if not m["id"]:
            check.append({"Mã Binance": sym, "Vấn đề": "Trùng ký hiệu / không tìm thấy trên CoinGecko",
                          "Gợi ý ID": ", ".join(m.get("candidates", [])) or "-"})
        elif not details.get(m["id"]):
            check.append({"Mã Binance": sym, "Vấn đề": "Không lấy được chi tiết", "Gợi ý ID": m["id"]})

    for cid, d in details.items():
        if not d:
            continue
        syms = sym_by_id.get(cid, [d["symbol"]])
        pairs = sum(len(assets.get(s, {}).get("pairs", [])) for s in syms)
        if not d["is_native"]:
            tokens.append({"Mã": "/".join(syms), "Tên": d["name"], "Chuỗi gốc": d["platform"],
                           "Hạng vốn hóa": d["market_cap_rank"], "Vốn hóa (USD)": d["market_cap_usd"],
                           "Có giới hạn nguồn cung": _yn(is_capped(d))})
            continue

        gh, sc, a = github.get(cid) or {}, scan.get(cid) or {}, ai.get(cid) or {}
        pq = sc.get("pq_status", "none")
        circ, mx = d.get("circulating_supply"), d.get("max_supply")
        active, capped = is_active(gh, d), is_capped(d)
        passed = pq in ("live", "testnet", "signal_strong") and capped and active
        natives.append({
            "_pq": pq,
            "Mã": "/".join(syms),
            "Tên": d["name"],
            "ĐẠT TẤT CẢ": _yn(passed),
            "Chống lượng tử": sc.get("pq_label", "Chưa quét"),
            "Nguồn đánh giá": sc.get("evidence", ""),
            "Chữ ký hàm băm": _yn(sc.get("hash_based")),
            "Chữ ký lattice": _yn(sc.get("lattice")),
            "Đa nền toán": _yn(sc.get("multi_family")),
            "Linh hoạt mã hóa": _yn(sc.get("agility")),
            "Giới hạn nguồn cung": _yn(capped),
            "Nguồn cung tối đa": mx,
            "Đã lưu hành (%)": round(circ / mx * 100, 1) if circ and mx else None,
            "Còn hoạt động": _yn(active),
            "Lần đẩy code gần nhất": (gh.get("latest_push") or "")[:10] or None,
            "Số ngày chưa đẩy code": gh.get("days_since_push"),
            "Commit 4 tuần (CoinGecko)": d.get("commits_4w"),
            "Sao GitHub": gh.get("stars"),
            "Hạng vốn hóa": d["market_cap_rank"],
            "Vốn hóa (USD)": d["market_cap_usd"],
            "AI đánh giá": a.get("status") or a.get("error", "")[:60] or None,
            "AI ghi chú": a.get("note_vi"),
            "AI trích dẫn": a.get("evidence_quote"),
            "AI độ tin cậy": a.get("confidence"),
            "Tóm tắt": sc.get("summary"),
            "Điểm từ khóa": sc.get("keyword_score"),
            "Từ khóa tìm thấy": ", ".join(f"{k}({n})" for k, n in (sc.get("keyword_hits") or {}).items()),
            "Tìm thấy ở": ", ".join(sc.get("found_in") or []),
            "Repo về quantum": "\n".join(sc.get("quantum_repos") or []),
            "Nguồn tham khảo": "\n".join(sc.get("sources") or []),
            "Trang chủ": d.get("homepage"),
            "GitHub": gh.get("main_repo") and f"https://github.com/{gh['main_repo']}",
            "Số cặp trên Binance": pairs,
            "Danh mục": ", ".join(d.get("categories") or [])[:200],
        })

    natives.sort(key=lambda r: (r["ĐẠT TẤT CẢ"] != YES, PQ_ORDER.get(r["_pq"], 9),
                                r["Hạng vốn hóa"] or 10**6))
    tokens.sort(key=lambda r: (r["Chuỗi gốc"] or "", r["Hạng vốn hóa"] or 10**6))
    return natives, tokens, check


def _write_sheet(ws, rows, fill_key=None, wrap_cols=()):
    if not rows:
        ws.append(["(không có dữ liệu)"])
        return
    headers = [h for h in rows[0] if not h.startswith("_")]
    ws.append(headers)
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="305496")
        c.alignment = Alignment(wrap_text=True, vertical="center")
    for r in rows:
        ws.append([r.get(h) for h in headers])
        if fill_key:
            color = FILL.get(r.get(fill_key), "FFFFFF")
            for c in ws[ws.max_row]:
                c.fill = PatternFill("solid", fgColor=color)
    for i, h in enumerate(headers, 1):
        width = min(max(len(str(h)), *(len(str(r.get(h) or "")) for r in rows[:200])) + 2, 55)
        ws.column_dimensions[get_column_letter(i)].width = max(width, 10)
        if h in wrap_cols:
            for row in ws.iter_rows(min_row=2, min_col=i, max_col=i):
                row[0].alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = ws.dimensions


def run():
    natives, tokens, check = build_rows()
    config.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y-%m-%d")
    xlsx = config.OUTPUT_DIR / f"nghien_cuu_coin_{stamp}.xlsx"

    wb = Workbook()
    ws = wb.active
    ws.title = "Chuỗi riêng (L1)"
    _write_sheet(ws, natives, fill_key="_pq",
                 wrap_cols=("Tóm tắt", "AI ghi chú", "Repo về quantum", "Nguồn tham khảo"))

    by_platform = {}
    for t in tokens:
        by_platform[t["Chuỗi gốc"]] = by_platform.get(t["Chuỗi gốc"], 0) + 1
    _write_sheet(wb.create_sheet("Token theo chuỗi"), tokens)
    _write_sheet(wb.create_sheet("Đếm token theo chuỗi"),
                 [{"Chuỗi gốc": k, "Số token trên Binance": v}
                  for k, v in sorted(by_platform.items(), key=lambda x: -x[1])])
    _write_sheet(wb.create_sheet("Cần kiểm tra"), check)

    guide = wb.create_sheet("Hướng dẫn")
    lines = [
        f"Ngày chạy: {stamp}",
        "ĐẠT TẤT CẢ = (chống lượng tử: đã chạy / đang thử / có dấu hiệu mạnh) + có giới hạn nguồn cung + còn hoạt động.",
        "Màu dòng: xanh đậm = đã chạy mạng chính, xanh nhạt = đang thử, vàng = có dấu hiệu từ khóa, cam = mới có lộ trình, cam nhạt = chỉ nghiên cứu / bản nháp.",
        "Nguồn đánh giá 'Nghiên cứu thủ công' lấy từ file known_pq.json (đáng tin hơn). 'Quét từ khóa' chỉ là dấu hiệu, cần tự kiểm tra.",
        "Cột AI chỉ để tham khảo; AI có thể hiểu sai. Luôn mở link nguồn để xác nhận.",
        f"Còn hoạt động = có đẩy code lên GitHub trong {config.ACTIVE_DAYS} ngày, hoặc CoinGecko ghi nhận commit trong 4 tuần.",
        "Nguồn cung lấy từ CoinGecko, có thể chậm cập nhật khi dự án đổi chính sách (ví dụ STRK). Kiểm tra lại với tài liệu dự án.",
        "Token (sheet 'Token theo chuỗi') có mức an toàn chữ ký phụ thuộc chuỗi gốc, nên không chấm riêng.",
        "Đây là công cụ hỗ trợ nghiên cứu, không phải lời khuyên đầu tư.",
    ]
    for line in lines:
        guide.append([line])
    guide.column_dimensions["A"].width = 130

    wb.save(xlsx)

    csv_path = config.OUTPUT_DIR / f"nghien_cuu_coin_{stamp}.csv"
    if natives:
        headers = [h for h in natives[0] if not h.startswith("_")]
        with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=headers, extrasaction="ignore")
            w.writeheader()
            w.writerows(natives)

    passed = [r["Mã"] for r in natives if r["ĐẠT TẤT CẢ"] == YES]
    print(f"   => Đã xuất {xlsx}")
    print(f"   => {len(natives)} chuỗi riêng, {len(tokens)} token, {len(check)} mục cần kiểm tra")
    print(f"   => Đạt tất cả tiêu chí ({len(passed)}): {', '.join(passed) or 'chưa có'}")
    return xlsx
