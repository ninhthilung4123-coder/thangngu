# Tool nghiên cứu coin trên Binance theo tiêu chí chống lượng tử

Tool tự động quét **toàn bộ coin đang giao dịch spot trên Binance**, rồi xuất ra một file Excel có:

- Coin nào là **chuỗi riêng (layer-1)**, coin nào là **token ăn theo** chuỗi khác
- Mức **chuẩn bị chống lượng tử**: đã chạy / đang thử / có dấu hiệu / mới có lộ trình / chỉ nghiên cứu / chưa thấy
- Có dùng **chữ ký hàm băm**, **lattice**, **đa nền toán**, **linh hoạt mã hóa** hay không
- **Nguồn cung** có giới hạn không, đã lưu hành bao nhiêu %
- Dự án **còn hoạt động** không (lần đẩy code gần nhất lên GitHub)
- Cột **ĐẠT TẤT CẢ** = chống lượng tử + giới hạn nguồn cung + còn hoạt động

## 1. Cài đặt (làm 1 lần)

1. Cài **Python 3.10 trở lên** từ python.org. Trên Windows nhớ tick ô *"Add Python to PATH"*.
2. Giải nén thư mục này, mở Terminal (Windows: Command Prompt / PowerShell) tại thư mục đó.
3. Cài thư viện:
   ```
   pip install -r requirements.txt
   ```

## 2. Khóa API (không bắt buộc nhưng nên có)

Không có khóa vẫn chạy được, chỉ chậm hơn nhiều.

| Khóa | Lấy ở đâu | Tác dụng |
|---|---|---|
| `COINGECKO_API_KEY` | coingecko.com → Developer Dashboard → tạo **Demo key** (miễn phí) | Nhanh gấp ~3 lần, ít bị chặn |
| `GITHUB_TOKEN` | github.com → Settings → Developer settings → Personal access tokens → tạo token **không cần tick quyền nào** | 5000 lượt/giờ thay vì 60 |
| `ANTHROPIC_API_KEY` | console.anthropic.com (trả phí theo lượt dùng) | Chỉ cần cho bước 6: AI đọc tài liệu |

Đặt khóa trước khi chạy:

**Windows (PowerShell):**
```
$env:COINGECKO_API_KEY="khóa_của_bạn"
$env:GITHUB_TOKEN="token_của_bạn"
```
**Mac / Linux:**
```
export COINGECKO_API_KEY="khóa_của_bạn"
export GITHUB_TOKEN="token_của_bạn"
```

## 3. Chạy

Chạy thử với 20 coin trước để chắc mọi thứ ổn:
```
python run.py --limit 20
```
Chạy đầy đủ:
```
python run.py
```
Kết quả nằm ở thư mục `output/`: file `nghien_cuu_coin_<ngày>.xlsx` và `.csv`.

**Thời gian ước tính** cho toàn bộ Binance (~400 coin): khoảng 20–30 phút nếu có đủ khóa, có thể tới 1–2 tiếng nếu không có khóa. Tool có cache, chạy lại trong 24 giờ gần như tức thì.

### Các lệnh hữu ích

| Lệnh | Tác dụng |
|---|---|
| `python run.py --from 4` | Chạy lại từ bước 4, giữ kết quả bước 1–3 |
| `python run.py --only 7` | Chỉ xuất lại Excel (ví dụ sau khi sửa `known_pq.json`) |
| `python run.py --skip-homepage` | Bỏ đọc trang chủ dự án, nhanh hơn |
| `python run.py --all-tokens` | Quét cả token, không chỉ chuỗi riêng |
| `python run.py --no-cache` | Lấy dữ liệu mới hoàn toàn |

Đang chạy mà bị ngắt (mất mạng, tắt máy...) thì cứ chạy lại lệnh cũ, tool tự bỏ qua phần đã lấy xong.

## 4. Cách tool hoạt động

Mỗi bước là một file riêng trong `steps/`. Bước nào cũng chỉ đọc kết quả bước trước (trong `data/`) và ghi kết quả của mình, nên **lỗi ở bước nào thì sửa và chạy lại đúng bước đó**, không ảnh hưởng bước khác.

| Bước | File | Việc |
|---|---|---|
| 1 | `s1_binance.py` | Lấy danh sách coin đang giao dịch spot từ API Binance |
| 2 | `s2_coingecko_map.py` | Ghép mã Binance với ID CoinGecko (xử lý trùng ký hiệu) |
| 3 | `s3_details.py` | Lấy chuỗi gốc, nguồn cung, vốn hóa, link GitHub, mô tả |
| 4 | `s4_github.py` | Kiểm tra lần đẩy code gần nhất, README, repo có chữ "quantum" |
| 5 | `s5_scan.py` | Chấm mức chống lượng tử: dữ liệu thủ công + quét từ khóa |
| 6 | `s6_ai_review.py` | *(Tùy chọn)* AI đọc các đoạn có từ khóa và đánh giá |
| 7 | `s7_export.py` | Gộp tất cả, xuất Excel/CSV |

Các file khác:
- `config.py`: từ khóa, trọng số, số ngày coi là "còn hoạt động", tốc độ gọi API
- `known_pq.json`: kết quả nghiên cứu thủ công (cập nhật 05/12/2026). **Bạn tự thêm coin vào đây** khi đã kiểm chứng, tool sẽ ưu tiên dữ liệu này.
- `lib/http.py`: gọi mạng có cache, tự thử lại khi bị giới hạn tốc độ
- `tests/`: chạy thử bằng dữ liệu giả, không cần mạng: `python -m pytest tests -q`

## 5. Đọc kết quả thế nào cho đúng

- **"Nghiên cứu thủ công"** đáng tin nhất. **"Quét từ khóa"** chỉ cho biết dự án *có nhắc tới*, không chứng minh đã làm thật. Nhiều dự án nhỏ ghi "quantum-safe" để quảng cáo.
- Cột **AI** chỉ để tham khảo. AI được dặn chỉ dựa vào đoạn văn thật, nhưng vẫn có thể sai. Trạng thái `marketing_only` nghĩa là chỉ nói chung chung, không nêu thuật toán.
- **Nguồn cung** lấy từ CoinGecko, đôi khi chậm cập nhật khi dự án đổi chính sách. Coin lọt top thì nên kiểm tra lại trên tài liệu của dự án.
- Token chạy trên chuỗi khác (sheet "Token theo chuỗi") an toàn tới đâu là do chuỗi gốc, nên không chấm riêng.
- Sheet **"Cần kiểm tra"** liệt kê coin trùng ký hiệu hoặc không lấy được dữ liệu. Nếu cần, tra tay rồi thêm vào `known_pq.json`.

> Đây là công cụ hỗ trợ nghiên cứu, không phải lời khuyên đầu tư.
