#!/usr/bin/env python3
"""Autonomous 4-at-a-time Batch Factory for Mini App Case using YEK Swarm + GitHub OTA Push."""

from __future__ import annotations

import argparse
import importlib
import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MINIAPPS_DIR = PROJECT_ROOT / "miniapps"
YEK_API = "http://127.0.0.1:4410"

COMMON_RULES = """
STRICT TECHNICAL REQUIREMENTS (OFFLINE-FIRST MOBILE MINI-APP FOR MINI APP CASE):
- Single self-contained index.html with embedded <style> and <script>, ZERO external CDN/fonts/scripts/images.
- Include <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">.
- 100% Turkish UI, genuinely interactive, rich, complete, zero placeholder/stub buttons (target ~260-420 clean lines total so the entire file completes cleanly with </script></body></html>).
- Isolated persistence helper MUST use window.MACBridge?.storageGet(APP_ID, k) and window.MACBridge?.storageSet(APP_ID, k, v) with localStorage fallback.
- Use window.MACBridge?.vibrate?.(25), copyText, shareText, notify, getLocation, setTorch gracefully with browser fallbacks where relevant.
- MUST define window.MACAppBack = function() { ... } returning true when closing an open modal/drawer or going back to previous subview/tab, and false at root.
- ANTI-AI-SLOP: Strictly follow the unique Design DNA specified (palette, typography, layout rhythm, tactile controls). Leave 48px top-right breathing room for host '← Kasa' pill.
- Output ONLY complete valid HTML starting with <!DOCTYPE html> and ending with </html>.
"""


def touch_heartbeat() -> None:
    subprocess.run(["/home/volpe/.local/bin/deadman-shutdown.sh", "--touch"], check=False)


def tg_send(msg: str) -> None:
    subprocess.run(["/home/volpe/.local/bin/tg-send", msg], check=False)


def load_all_catalog() -> list[dict]:
    items: list[dict] = []
    sys.path.insert(0, str(PROJECT_ROOT / "builder"))
    for mod_name in ("catalog_part1", "catalog_part2", "catalog_part3"):
        try:
            mod = importlib.import_module(mod_name)
            items.extend(getattr(mod, "APPS", []))
        except ModuleNotFoundError:
            continue
    return sorted(items, key=lambda x: int(x["number"]))


def yek_dispatch(target_path: str, goal: str) -> str:
    req = urllib.request.Request(
        f"{YEK_API}/api/dispatch",
        data=json.dumps(
            {
                "role": "coder",
                "mode": "full",
                "target_path": target_path,
                "goal": goal,
            }
        ).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=15) as r:
        data = json.loads(r.read().decode("utf-8"))
        return str(data["job_id"])


def yek_poll_done(job_ids: list[str], timeout_sec: int = 180) -> dict[str, dict]:
    deadline = time.monotonic() + timeout_sec
    wanted = set(job_ids)
    last_seen: dict[str, dict] = {}
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(f"{YEK_API}/api/snapshot", timeout=10) as r:
                snap = json.loads(r.read().decode("utf-8"))
            for j in snap.get("jobs", []):
                if j["job_id"] in wanted:
                    last_seen[j["job_id"]] = j
            if len(last_seen) == len(wanted) and all(
                last_seen[jid]["status"] in ("done", "failed") for jid in wanted
            ):
                return last_seen
        except Exception:
            pass
        time.sleep(2.5)
    return last_seen


def build_prompt(app: dict) -> str:
    feats = "\n".join(f"  {i + 1}) {f}" for i, f in enumerate(app["features"]))
    return (
        f"Build Mini-App #{app['number']}: {app['name']} ({app['category']}, APP_ID='{app['id']}').\n"
        f"Mythological meaning: {app['mythological_meaning']}\n"
        f"Core purpose: {app['description']}\n"
        f"Design DNA: {app['theme_dna']}\n"
        f"Implement ALL of these unique features as real, working, interactive Turkish UI modules with persistent state:\n"
        f"{feats}\n"
        f"{COMMON_RULES}"
    )


def verify_folder(folder: str) -> tuple[bool, list[str]]:
    sys.path.insert(0, str(PROJECT_ROOT / "builder"))
    import verify_batch
    import runtime_test

    ok, issues, _ = verify_batch.verify_app(folder)
    if not ok:
        return False, issues
    httpd, port = runtime_test.start_server()
    try:
        rt = runtime_test.run_runtime_test(folder, port)
    finally:
        httpd.shutdown()
    if not rt.get("ok"):
        errs = rt.get("js_errors") or [rt.get("error", "runtime test failed")]
        return False, [f"Runtime JS error: {e}" for e in errs]
    if rt.get("overflow_360"):
        return False, [f"Mobile 360px horizontal overflow (scrollWidth={rt.get('scroll_width')} > 360)"]
    return True, []


def run_single_batch(apps: list[dict], batch_label: str) -> tuple[list[str], list[str]]:
    touch_heartbeat()
    folders: list[str] = []
    job_map: dict[str, tuple[str, dict]] = {}

    for app in apps:
        folder = f"{int(app['number']):03d}-{app['id']}"
        folders.append(folder)
        app_dir = MINIAPPS_DIR / folder
        app_dir.mkdir(parents=True, exist_ok=True)
        manifest = {
            "id": app["id"],
            "number": int(app["number"]),
            "name": app["name"],
            "mythological_meaning": app["mythological_meaning"],
            "category": app["category"],
            "version": "1.0.0",
            "build": 1,
            "short_description": app["short_description"],
            "description": app["description"],
            "features": app["features"],
            "changelog": [f"v1.0.0: İlk tam sürüm — {len(app['features'])} özgün özellik, izole depolama ve geri tuşu desteği."],
            "theme_dna": app["theme_dna"],
            "permissions": app.get("permissions", []),
            "entry_point": "index.html",
            "icon_svg": app["icon_svg"],
        }
        (app_dir / "manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        jid = yek_dispatch(str(app_dir / "index.html"), build_prompt(app))
        job_map[jid] = (folder, app)
        print(f"DISPATCHED {folder} -> {jid}", flush=True)
        time.sleep(6.0)

    yek_poll_done(list(job_map.keys()), timeout_sec=210)
    touch_heartbeat()

    # Validate & automatic retry (with cooldown breather if needed) for any failed/truncated app
    passed: list[str] = []
    retry_list: list[tuple[str, dict, list[str]]] = []
    for _jid, (folder, app) in job_map.items():
        ok, issues = verify_folder(folder)
        if ok:
            passed.append(folder)
            print(f"PASS {folder}", flush=True)
        else:
            retry_list.append((folder, app, issues))

    retry_jobs: dict[str, tuple[str, dict]] = {}
    if retry_list:
        print(f"Cooling down 25s before retrying {len(retry_list)} app(s)...", flush=True)
        time.sleep(25.0)
        touch_heartbeat()
        for folder, app, issues in retry_list:
            print(f"RETRY {folder}: {issues}", flush=True)
            fix_hint = (
                f"\nIMPORTANT PREVIOUS ATTEMPT ISSUES TO FIX: {'; '.join(issues)}. "
                f"Keep code clean and concise (~280-360 lines) so it NEVER truncates and ends with </script></body></html>."
            )
            rjid = yek_dispatch(str(MINIAPPS_DIR / folder / "index.html"), build_prompt(app) + fix_hint)
            retry_jobs[rjid] = (folder, app)
            time.sleep(6.0)

    failed: list[str] = []
    if retry_jobs:
        yek_poll_done(list(retry_jobs.keys()), timeout_sec=210)
        touch_heartbeat()
        for _rjid, (folder, _app) in retry_jobs.items():
            ok, issues = verify_folder(folder)
            if ok:
                passed.append(folder)
                print(f"PASS (retry) {folder}", flush=True)
            else:
                failed.append(folder)
                print(f"FAIL (after retry) {folder}: {issues}", flush=True)

    if passed:
        nums = [f"{int(a['number']):02d}" for a in apps if f"{int(a['number']):03d}-{a['id']}" in passed]
        names = [a["name"] for a in apps if f"{int(a['number']):03d}-{a['id']}" in passed]
        commit_msg = f"feat({batch_label}): add apps {','.join(nums)} ({', '.join(names)})"
        # Record structured in-app batch report into reports.json (no Telegram spam per batch)
        rep_path = PROJECT_ROOT / "reports.json"
        rep_data = json.loads(rep_path.read_text(encoding="utf-8")) if rep_path.exists() else {"reports": []}
        rep_data["reports"].insert(
            0,
            {
                "batch": batch_label,
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "published": [
                    {"number": int(a["number"]), "id": a["id"], "name": a["name"], "version": "1.0.0", "status": "done"}
                    for a in apps
                    if f"{int(a['number']):03d}-{a['id']}" in passed
                ],
                "failed": failed,
            },
        )
        rep_data["reports"] = rep_data["reports"][:120]
        rep_path.write_text(json.dumps(rep_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        subprocess.run(["git", "add", "reports.json"], cwd=PROJECT_ROOT, check=False)
        subprocess.run(
            [sys.executable, str(PROJECT_ROOT / "builder" / "build_pkg.py"), *passed, "--push", "--message", commit_msg],
            cwd=PROJECT_ROOT,
            check=True,
        )
    return passed, failed


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--end", type=int, required=True)
    parser.add_argument("--batch-size", type=int, default=4)
    parser.add_argument("--missing-only", action="store_true", help="Skip apps already published in build_state.json")
    args = parser.parse_args()

    published_ids: set[str] = set()
    state_path = PROJECT_ROOT / "build_state.json"
    if args.missing_only and state_path.exists():
        st = json.loads(state_path.read_text(encoding="utf-8"))
        published_ids = {k for k, v in (st.get("apps") or {}).items() if v.get("status") == "published"}

    catalog = [
        a for a in load_all_catalog()
        if args.start <= int(a["number"]) <= args.end and (not args.missing_only or a["id"] not in published_ids)
    ]
    if not catalog:
        print("All apps in range are already published!", flush=True)
        return 0

    all_failed: list[str] = []
    for i in range(0, len(catalog), args.batch_size):
        chunk = catalog[i : i + args.batch_size]
        label = f"batch-{chunk[0]['number']:02d}-{chunk[-1]['number']:02d}"
        print(f"\n=== RUNNING {label} ===", flush=True)
        _, failed = run_single_batch(chunk, label)
        all_failed.extend(failed)
        touch_heartbeat()

    print(f"\nCOMPLETED RANGE {args.start}-{args.end}. Failed needing manual fix: {all_failed}", flush=True)
    return 0 if not all_failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
