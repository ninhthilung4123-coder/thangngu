"""Đọc/ghi kết quả trung gian của từng bước ra thư mục data/.

Mỗi bước chỉ đọc file của bước trước và ghi file của mình,
nên lỗi ở bước nào thì chạy lại đúng bước đó.
"""
import json

import config


def save(name, data):
    config.DATA_DIR.mkdir(parents=True, exist_ok=True)
    path = config.DATA_DIR / f"{name}.json"
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def load(name, required=True):
    path = config.DATA_DIR / f"{name}.json"
    if not path.exists():
        if required:
            raise SystemExit(f"Thiếu file {path.name}. Hãy chạy bước trước đó.")
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def load_known():
    path = config.ROOT / "known_pq.json"
    return json.loads(path.read_text(encoding="utf-8"))
