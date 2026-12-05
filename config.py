"""Cấu hình chung cho tool nghiên cứu coin.

Sửa file này để đổi từ khóa, trọng số, giới hạn tốc độ gọi API...
Khóa API đọc từ biến môi trường (không ghi thẳng vào code).
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"          # kết quả trung gian của từng bước (JSON)
CACHE_DIR = ROOT / ".cache"       # cache phản hồi API, chạy lại không tốn lượt gọi
OUTPUT_DIR = ROOT / "output"      # file Excel/CSV cuối cùng

# ---- Khóa API (tùy chọn, đặt bằng biến môi trường) ----
COINGECKO_API_KEY = os.getenv("COINGECKO_API_KEY", "")   # Demo key miễn phí: nhanh hơn, ít bị chặn
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")             # Token GitHub: 5000 lượt/giờ thay vì 60
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")   # Chỉ cần nếu chạy bước 6 (AI đọc tài liệu)
AI_MODEL = os.getenv("AI_MODEL", "claude-sonnet-5-5")

# ---- Địa chỉ API ----
BINANCE_URLS = [
    "https://api.binance.com/api/v3/exchangeInfo",
    "https://data-api.binance.vision/api/v3/exchangeInfo",  # dự phòng
]
COINGECKO_BASE = (
    "https://pro-api.coingecko.com/api/v3"
    if os.getenv("COINGECKO_PRO") == "1"
    else "https://api.coingecko.com/api/v3"
)
GITHUB_API = "https://api.github.com"
ANTHROPIC_URL = "https://api.anthropic.com/v1/messages"

# ---- Giới hạn tốc độ: số giây tối thiểu giữa 2 lần gọi cùng một máy chủ ----
MIN_INTERVAL = {
    "api.binance.com": 0.2,
    "data-api.binance.vision": 0.2,
    "api.coingecko.com": 2.2 if COINGECKO_API_KEY else 6.5,
    "pro-api.coingecko.com": 0.5,
    "api.github.com": 0.8 if GITHUB_TOKEN else 2.0,
    "api.anthropic.com": 1.0,
}
DEFAULT_INTERVAL = 1.0
CACHE_TTL_HOURS = 24
HTTP_TIMEOUT = 30
MAX_RETRIES = 5

# ---- Lọc coin ----
QUOTE_ASSETS_IGNORE = set()          # để trống = lấy mọi cặp đang giao dịch
STABLE_HINTS = {"USDT", "USDC", "FDUSD", "TUSD", "DAI", "USDP", "BUSD", "EUR", "TRY", "BRL", "USD1", "XUSD", "AEUR"}
ACTIVE_DAYS = 90                     # có commit trong 90 ngày => coi là còn hoạt động

# ---- Từ khóa chống lượng tử và trọng số ----
# Trọng số cao = bằng chứng mạnh (tên thuật toán cụ thể), thấp = chỉ là nhắc tới chung chung
PQ_KEYWORDS = {
    "post-quantum": 2, "post quantum": 2, "quantum-resistant": 2, "quantum resistant": 2,
    "quantum-safe": 2, "quantum safe": 2, "pqc": 1,
    "ml-dsa": 4, "dilithium": 4, "fips 204": 4, "fips-204": 4,
    "falcon-512": 4, "falcon-1024": 4, "falcon signature": 4,
    "slh-dsa": 4, "sphincs": 4, "fips 205": 4, "fips-205": 4,
    "xmss": 4, "winternitz": 3, "lamport signature": 3, "hash-based signature": 3,
    "ml-kem": 3, "kyber": 3, "lattice-based": 2,
    "crypto-agility": 2, "cryptographic agility": 2, "crypto agility": 2,
    "account abstraction": 1, "hybrid signature": 3,
}
HASH_BASED_TERMS = ["sphincs", "slh-dsa", "xmss", "winternitz", "lamport", "hash-based signature", "fips 205", "fips-205"]
LATTICE_TERMS = ["ml-dsa", "dilithium", "falcon", "fips 204", "fips-204", "lattice", "ml-kem", "kyber"]
AGILITY_TERMS = ["crypto-agility", "cryptographic agility", "crypto agility", "account abstraction", "lock script", "key rotation"]

# Số ký tự tối đa lấy từ mỗi nguồn văn bản (README, trang chủ...) để quét/gửi AI
MAX_TEXT_CHARS = 60000
AI_MAX_INPUT_CHARS = 24000
