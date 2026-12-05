"""Gọi HTTP có cache, tự thử lại và giới hạn tốc độ.

Mọi bước đều gọi mạng qua module này, nên muốn đổi cách gọi (proxy, timeout...)
chỉ cần sửa ở đây. Khi test, có thể thay hàm `_send` bằng hàm giả lập.
"""
import hashlib
import json
import time
from urllib.parse import urlparse

import requests

import config

_session = requests.Session()
_session.headers["User-Agent"] = "coin-research-tool/1.0"
_last_call = {}
use_cache = True


class HttpError(Exception):
    def __init__(self, status, url, body=""):
        super().__init__(f"HTTP {status} khi gọi {url}: {body[:200]}")
        self.status = status
        self.url = url


def _cache_path(method, url, params, body):
    key = json.dumps([method, url, params or {}, body or ""], sort_keys=True)
    return config.CACHE_DIR / (hashlib.sha1(key.encode()).hexdigest() + ".json")


def _wait_turn(host):
    gap = config.MIN_INTERVAL.get(host, config.DEFAULT_INTERVAL)
    elapsed = time.time() - _last_call.get(host, 0)
    if elapsed < gap:
        time.sleep(gap - elapsed)
    _last_call[host] = time.time()


def _send(method, url, params=None, headers=None, json_body=None):
    """Gửi yêu cầu thật. Trả về (status, text, headers)."""
    r = _session.request(method, url, params=params, headers=headers, json=json_body,
                         timeout=config.HTTP_TIMEOUT)
    return r.status_code, r.text, dict(r.headers)


def request(method, url, params=None, headers=None, json_body=None, parse_json=True,
            ttl_hours=None, cache=True, allow_404=False):
    ttl = config.CACHE_TTL_HOURS if ttl_hours is None else ttl_hours
    body_key = json.dumps(json_body, sort_keys=True) if json_body else ""
    path = _cache_path(method, url, params, body_key)

    if use_cache and cache and path.exists():
        saved = json.loads(path.read_text(encoding="utf-8"))
        if time.time() - saved["t"] < ttl * 3600:
            return _decode(saved["status"], saved["text"], parse_json, url, allow_404)

    host = urlparse(url).netloc
    delay = 5
    for attempt in range(1, config.MAX_RETRIES + 1):
        _wait_turn(host)
        try:
            status, text, resp_headers = _send(method, url, params, headers, json_body)
        except requests.RequestException as e:
            if attempt == config.MAX_RETRIES:
                raise
            print(f"   ! Lỗi mạng ({e.__class__.__name__}), thử lại sau {delay}s...")
            time.sleep(delay)
            delay = min(delay * 2, 120)
            continue

        if status == 429 or status >= 500:
            wait = _retry_after(resp_headers) or delay
            if attempt == config.MAX_RETRIES:
                raise HttpError(status, url, text)
            print(f"   ! {host} trả {status}, chờ {wait}s rồi thử lại ({attempt}/{config.MAX_RETRIES})")
            time.sleep(wait)
            delay = min(delay * 2, 120)
            continue

        if status == 403 and "rate limit" in text.lower():
            reset = resp_headers.get("X-RateLimit-Reset") or resp_headers.get("x-ratelimit-reset")
            wait = max(5, int(reset) - int(time.time()) + 2) if reset else delay
            wait = min(wait, 3700)
            print(f"   ! Hết lượt gọi {host}, chờ {wait}s (đặt GITHUB_TOKEN để tăng giới hạn)")
            time.sleep(wait)
            continue

        if use_cache and cache and (status < 400 or (allow_404 and status == 404)):
            config.CACHE_DIR.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({"t": time.time(), "status": status, "text": text}),
                            encoding="utf-8")
        return _decode(status, text, parse_json, url, allow_404)

    raise HttpError(0, url, "hết số lần thử")


def _retry_after(h):
    v = h.get("Retry-After") or h.get("retry-after")
    try:
        return min(int(float(v)), 300) if v else None
    except ValueError:
        return None


def _decode(status, text, parse_json, url, allow_404):
    if status == 404 and allow_404:
        return None
    if status >= 400:
        raise HttpError(status, url, text)
    return json.loads(text) if parse_json else text


def get(url, **kw):
    return request("GET", url, **kw)


def post(url, **kw):
    return request("POST", url, **kw)
