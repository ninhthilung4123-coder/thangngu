"""Bước 4: Kiểm tra mức độ hoạt động trên GitHub và lấy README.

Chỉ chạy cho chuỗi riêng (layer-1), vì token ăn theo chuỗi khác thì
mức an toàn do chuỗi gốc quyết định. Dùng --all-tokens nếu muốn quét hết.

Lấy: lần đẩy code gần nhất, số sao, README của repo chính,
và các repo có chữ "quantum" trong tổ chức đó.

Ra file: data/s4_github.json  {"coin_id": {...}}
"""
import re
import time
from datetime import datetime, timezone

import config
from lib import http, store

GH_RE = re.compile(r"github\.com/([^/\s#?]+)(?:/([^/\s#?]+))?", re.I)


def _headers(raw=False):
    h = {"Accept": "application/vnd.github.raw" if raw else "application/vnd.github+json"}
    if config.GITHUB_TOKEN:
        h["Authorization"] = f"Bearer {config.GITHUB_TOKEN}"
    return h


def parse_github(urls):
    """Trả về danh sách (owner, repo|None), bỏ trùng, giữ thứ tự."""
    seen, out = set(), []
    for u in urls:
        m = GH_RE.search(u or "")
        if not m:
            continue
        owner = m.group(1)
        repo = (m.group(2) or "").removesuffix(".git") or None
        key = (owner.lower(), (repo or "").lower())
        if key not in seen:
            seen.add(key)
            out.append((owner, repo))
    return out


def _days_since(iso):
    if not iso:
        return None
    dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return (datetime.now(timezone.utc) - dt).days


def _org_repos(owner):
    for kind in ("orgs", "users"):
        repos = http.get(f"{config.GITHUB_API}/{kind}/{owner}/repos",
                         params={"per_page": 100, "sort": "pushed"}, headers=_headers(),
                         ttl_hours=24, allow_404=True)
        if repos is not None:
            return repos
    return []


def inspect(owners_repos):
    if not owners_repos:
        return {"github_found": False}
    owner, repo = owners_repos[0]
    main = None
    latest_push = None
    if repo:
        main = http.get(f"{config.GITHUB_API}/repos/{owner}/{repo}", headers=_headers(),
                        ttl_hours=24, allow_404=True)
    org_repos = _org_repos(owner)
    real = [r for r in org_repos if not r.get("fork") and not r.get("archived")]
    if real:
        latest_push = max(r.get("pushed_at") or "" for r in real) or None
        if main is None:
            main = max(real, key=lambda r: r.get("stargazers_count", 0))
    if main and (not latest_push or (main.get("pushed_at") or "") > latest_push):
        latest_push = main.get("pushed_at")

    readme = ""
    if main:
        readme = http.get(f"{config.GITHUB_API}/repos/{main['full_name']}/readme",
                          headers=_headers(raw=True), parse_json=False, ttl_hours=72,
                          allow_404=True) or ""

    quantum_repos = []
    try:
        res = http.get(f"{config.GITHUB_API}/search/repositories",
                       params={"q": f"quantum in:name,description,readme user:{owner}", "per_page": 10},
                       headers=_headers(), ttl_hours=72, allow_404=True)
        for r in (res or {}).get("items", []):
            quantum_repos.append({"name": r["full_name"], "desc": (r.get("description") or "")[:200],
                                  "pushed_at": r.get("pushed_at"), "url": r.get("html_url")})
    except http.HttpError as e:
        print(f"   ! Không tìm được repo quantum của {owner}: {e.status}")

    days = _days_since(latest_push)
    return {
        "github_found": True,
        "owner": owner,
        "main_repo": main["full_name"] if main else None,
        "stars": main.get("stargazers_count") if main else None,
        "repo_count": len(real),
        "latest_push": latest_push,
        "days_since_push": days,
        "readme": readme[: config.MAX_TEXT_CHARS],
        "quantum_repos": quantum_repos,
    }


def run(all_tokens=False):
    details = store.load("s3_details")
    old = store.load("s4_github", required=False) or {}
    targets = [d for d in details.values() if d and (all_tokens or d["is_native"])]
    out = {}
    for i, d in enumerate(targets, 1):
        cid = d["id"]
        if cid in old and old[cid].get("_ok"):
            out[cid] = old[cid]
            continue
        try:
            info = inspect(parse_github(d.get("github") or []))
            info["_ok"] = True
        except Exception as e:  # noqa: BLE001
            print(f"   ! Lỗi GitHub {cid}: {e}")
            info = {"github_found": None, "error": str(e)[:200], "_ok": False}
        out[cid] = info
        if i % 5 == 0 or i == len(targets):
            print(f"   {i}/{len(targets)} dự án")
            store.save("s4_github", out)
    store.save("s4_github", out)
    active = sum(1 for v in out.values()
                 if v.get("days_since_push") is not None and v["days_since_push"] <= config.ACTIVE_DAYS)
    print(f"   => {active}/{len(out)} dự án có đẩy code trong {config.ACTIVE_DAYS} ngày qua "
          f"(lúc chạy: {time.strftime('%Y-%m-%d')})")
    return out
