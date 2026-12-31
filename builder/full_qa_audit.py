#!/usr/bin/env python3
"""Parallel full-suite headless Chromium runtime QA audit for all Mini App Case modules.

Runs real Opera headless 360x800 checks across all miniapps/, prints failures,
and optionally writes per-app QA badges + qa_summary into reports.json and registry.json.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import functools
import http.server
import json
import socketserver
import sys
import threading
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "builder"))
import runtime_test as rt  # noqa: E402

MINIAPPS_DIR = PROJECT_ROOT / "miniapps"
REPORTS_PATH = PROJECT_ROOT / "reports.json"
REGISTRY_PATH = PROJECT_ROOT / "registry.json"


class ThreadingTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True


def start_threaded_server() -> tuple[ThreadingTCPServer, int]:
    handler = functools.partial(rt.ProbingHandler, directory=str(MINIAPPS_DIR))
    httpd = ThreadingTCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, port


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--write-reports", action="store_true", help="Write qa_summary & app_tests to reports.json and registry.json")
    parser.add_argument("folders", nargs="*", help="Optional subset of folder names")
    args = parser.parse_args()

    if args.folders:
        folders = args.folders
    else:
        folders = sorted(p.name for p in MINIAPPS_DIR.iterdir() if p.is_dir() and (p / "manifest.json").exists())

    httpd, port = start_threaded_server()
    results: dict[str, dict] = {}
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
            futs = {ex.submit(rt.run_runtime_test, f, port): f for f in folders}
            for fut in concurrent.futures.as_completed(futs):
                f = futs[fut]
                r = fut.result()
                results[f] = r
    finally:
        httpd.shutdown()

    passed = 0
    failed_list: list[tuple[str, dict]] = []
    total_js_errs = 0
    app_tests_by_id: dict[str, dict] = {}
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    for f in folders:
        r = results[f]
        errs = r.get("js_errors", [])
        ov = bool(r.get("overflow_360", False))
        strict_ok = bool(r.get("ok")) and not ov
        total_js_errs += len(errs)

        mf_path = MINIAPPS_DIR / f / "manifest.json"
        app_id = f
        if mf_path.exists():
            try:
                app_id = json.loads(mf_path.read_text(encoding="utf-8")).get("id", f)
            except Exception:
                pass

        app_tests_by_id[app_id] = {
            "passed": strict_ok,
            "js_errors": len(errs),
            "mobile_ok": not ov,
            "scroll_width": r.get("scroll_width", 0),
            "back_ok": bool(r.get("back_fn_ok", False)),
            "buttons": r.get("buttons", 0),
            "tested_at": now_iso,
        }

        if strict_ok:
            passed += 1
        else:
            failed_list.append((f, r))
            print(f"[FAIL] {f} | errs={errs} | back={r.get('back_fn_ok')} | sw={r.get('scroll_width')} | err={r.get('error','')}")

    print(f"\nFULL AUDIT: {passed}/{len(folders)} STRICT PASS | failed={len(failed_list)} | total_js_errors={total_js_errs}")

    if args.write_reports:
        rep = json.loads(REPORTS_PATH.read_text(encoding="utf-8")) if REPORTS_PATH.exists() else {"reports": []}
        merged_tests = rep.setdefault("app_tests", {})
        merged_tests.update(app_tests_by_id)
        tot_all = len(merged_tests)
        pass_all = sum(1 for v in merged_tests.values() if v.get("passed"))
        err_all = sum(int(v.get("js_errors", 0)) for v in merged_tests.values())
        rep["qa_summary"] = {
            "passed": pass_all,
            "total": tot_all,
            "failed": tot_all - pass_all,
            "js_errors": err_all,
            "tested_at": now_iso,
            "note": "Headless Chromium (360x800 mobil viewport) ile gerçek tarayıcı runtime testi yapıldı.",
        }
        REPORTS_PATH.write_text(json.dumps(rep, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        if REGISTRY_PATH.exists():
            reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
            for a in reg.get("apps", []):
                if a.get("id") in merged_tests:
                    a["test_report"] = merged_tests[a["id"]]
            REGISTRY_PATH.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Updated reports.json and registry.json with live QA badges ({pass_all}/{tot_all} PASS).")

    return 0 if not failed_list else 1


if __name__ == "__main__":
    raise SystemExit(main())
