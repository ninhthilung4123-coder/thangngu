"""Chạy toàn bộ quy trình nghiên cứu coin trên Binance.

Ví dụ:
  python run.py                 # chạy hết bước 1 -> 7
  python run.py --from 4        # chạy lại từ bước 4 (dùng kết quả cũ của bước 1-3)
  python run.py --only 7        # chỉ xuất lại file Excel
  python run.py --limit 20      # chạy thử với 20 coin đầu tiên
  python run.py --no-cache      # bỏ qua cache, lấy dữ liệu mới hoàn toàn
"""
import argparse
import sys
import time

from lib import http
from steps import (s1_binance, s2_coingecko_map, s3_details, s4_github, s5_scan,
                   s6_ai_review, s7_export)

STEPS = {
    1: ("Lấy danh sách coin trên Binance", lambda a: s1_binance.run(limit=a.limit)),
    2: ("Ghép mã coin với CoinGecko", lambda a: s2_coingecko_map.run()),
    3: ("Lấy chi tiết, nguồn cung, chuỗi gốc", lambda a: s3_details.run()),
    4: ("Kiểm tra hoạt động GitHub", lambda a: s4_github.run(all_tokens=a.all_tokens)),
    5: ("Chấm mức chống lượng tử", lambda a: s5_scan.run(all_tokens=a.all_tokens,
                                                         skip_homepage=a.skip_homepage)),
    6: ("AI đọc tài liệu (tùy chọn)", lambda a: s6_ai_review.run(review_all=a.ai_all)),
    7: ("Xuất Excel", lambda a: s7_export.run()),
}


def main(argv=None):
    p = argparse.ArgumentParser(description="Nghiên cứu coin trên Binance theo tiêu chí chống lượng tử")
    p.add_argument("--from", dest="start", type=int, default=1, help="bắt đầu từ bước số mấy")
    p.add_argument("--to", dest="end", type=int, default=7, help="dừng ở bước số mấy")
    p.add_argument("--only", type=int, help="chỉ chạy đúng một bước")
    p.add_argument("--limit", type=int, help="chỉ lấy N coin đầu tiên (để chạy thử)")
    p.add_argument("--no-cache", action="store_true", help="không dùng cache")
    p.add_argument("--all-tokens", action="store_true", help="quét cả token, không chỉ chuỗi riêng")
    p.add_argument("--skip-homepage", action="store_true", help="không đọc trang chủ (nhanh hơn)")
    p.add_argument("--ai-all", action="store_true", help="bước 6: cho AI xét cả coin đã có dữ liệu thủ công")
    a = p.parse_args(argv)

    http.use_cache = not a.no_cache
    steps = [a.only] if a.only else range(a.start, a.end + 1)
    t0 = time.time()
    for n in steps:
        name, fn = STEPS[n]
        print(f"\n[Bước {n}] {name}")
        t = time.time()
        fn(a)
        print(f"   (mất {time.time() - t:.0f}s)")
    print(f"\nXong sau {(time.time() - t0) / 60:.1f} phút.")


if __name__ == "__main__":
    sys.exit(main())
