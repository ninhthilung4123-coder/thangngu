# Bàn giao dự án: Tool nghiên cứu coin trên Binance

## Mục tiêu
Quét mọi coin đang giao dịch spot trên Binance, lọc theo 3 tiêu chí của người dùng:
1. Chuẩn bị chống lượng tử (chữ ký hàm băm, lattice, đa nền toán, linh hoạt mã hóa)
2. Nguồn cung có giới hạn (như Bitcoin)
3. Dự án còn hoạt động (GitHub có đẩy code trong 90 ngày)
Xuất Excel để người dùng lọc và sắp xếp. Người dùng nói tiếng Việt, mọi thông báo và giao diện bằng tiếng Việt.

## Trạng thái hiện tại (2026-12-05)
- Đã viết đủ 7 bước trong `steps/`, chạy bằng `python run.py`. Xem README.md.
- `python -m pytest tests -q` đạt 4/4, nhưng **chỉ dùng dữ liệu giả lập**.
- **CHƯA chạy với API thật** (môi trường lúc viết bị chặn mạng). Việc đầu tiên cần làm là chạy `python run.py --limit 20` và sửa lỗi phát sinh.

## Các chỗ cần kiểm tra khi chạy thật
- `s2`: endpoint CoinGecko `/exchanges/binance/tickers` có phân trang đúng không, tên trường `coin_id` / `target_coin_id`.
- `s3`: coin gốc nhận diện bằng `asset_platform_id` rỗng. Cần xác minh với vài coin đa chuỗi (BNB, AVAX, NEAR).
- `s4`: API tìm kiếm GitHub giới hạn 10 lượt/phút nếu không có token. Kiểm tra cơ chế chờ trong `lib/http.py`.
- `s5`: nhiều trang chủ render bằng JavaScript nên đọc ra gần như rỗng. Đây là giới hạn đã biết.
- `s6`: model mặc định `claude-sonnet-5-5`, đổi qua biến môi trường `AI_MODEL`.

## Quy tắc kiến trúc (giữ nguyên)
- Mỗi bước chỉ đọc `data/s{n-1}*.json` và ghi `data/s{n}*.json`. Không gọi chéo logic giữa các bước.
- Mọi lệnh gọi mạng đi qua `lib/http.py` (có cache, thử lại, giới hạn tốc độ). Test thay `http._send` bằng hàm giả.
- `known_pq.json` là dữ liệu nghiên cứu thủ công và được ưu tiên hơn quét từ khóa. Khi thêm coin phải ghi nguồn.
- Sửa xong phải chạy test. Thêm test cho mỗi lỗi đã sửa.

## Ý tưởng làm tiếp (hỏi người dùng trước)
- Tự động chạy hằng tuần và báo khi có coin mới đạt chuẩn.
- Đọc thêm whitepaper PDF và trang docs của dự án.
- Theo dõi thay đổi chính sách nguồn cung (CoinGecko đôi khi chậm cập nhật).
