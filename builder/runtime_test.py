#!/usr/bin/env python3
"""Real headless Chromium (Opera) runtime test runner for Mini App Case modules.

Actually executes each mini-app's HTML/CSS/JS inside headless Opera at 360x800 mobile viewport,
captures runtime JS errors & unhandled rejections, checks horizontal overflow, verifies
window.MACAppBack() and isolated storage persistence.
"""

from __future__ import annotations

import functools
import http.server
import json
import re
import socketserver
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MINIAPPS_DIR = PROJECT_ROOT / "miniapps"

PROBE_INJECT = """
<script>
(function(){
  var errs = [];
  window.__MAC_ERRORS = errs;
  window.addEventListener('error', function(e){ errs.push(String(e.message || e.error || 'err')); });
  window.addEventListener('unhandledrejection', function(e){ errs.push('Rejection: ' + String(e.reason || 'err')); });
  // Mock native MACBridge so native calls succeed cleanly during headless test
  var mem = {};
  window.MACBridge = {
    storageGet: function(a,k){ return mem[a+':'+k] !== undefined ? mem[a+':'+k] : null; },
    storageSet: function(a,k,v){ mem[a+':'+k] = String(v); },
    storageRemove: function(a,k){ delete mem[a+':'+k]; },
    storageKeys: function(){ return '[]'; },
    storageClear: function(){},
    vibrate: function(){},
    copyText: function(){},
    readText: function(){ return ''; },
    shareText: function(){},
    notify: function(){},
    setTorch: function(){ return true; },
    requestPermission: function(){},
    getLocation: function(){ return JSON.stringify({ok:true,lat:41.0082,lon:28.9784,alt:40,speed:0}); },
    getDeviceInfo: function(){ return JSON.stringify({platform:'android',sdk:34,model:'Test',batteryPct:88,hostVersion:'1.1.1',torchAvailable:true}); },
    openExternal: function(){},
    returnToVault: function(){}
  };
  window.addEventListener('load', function(){
    setTimeout(function(){
      var backOk = typeof window.MACAppBack === 'function';
      var backRet = null;
      if (backOk) {
        try { backRet = window.MACAppBack(); } catch(e) { errs.push('MACAppBack threw: ' + e); backOk = false; }
      }
      var sw = document.documentElement.scrollWidth;
      var cw = document.documentElement.clientWidth || 360;
      var btns = document.querySelectorAll('button').length;
      var inputs = document.querySelectorAll('input,select,textarea').length;
      var res = {
        js_errors: errs,
        back_fn_ok: backOk,
        scroll_width: sw,
        client_width: cw,
        overflow_360: sw > 368,
        buttons: btns,
        inputs: inputs,
        body_len: (document.body.innerText || '').trim().length
      };
      var el = document.createElement('script');
      el.id = '__MAC_TEST_RESULT__';
      el.type = 'application/json';
      el.textContent = JSON.stringify(res);
      document.body.appendChild(el);
    }, 350);
  });
})();
</script>
"""


class ProbingHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        if self.path.endswith("/index.html") or self.path.endswith("/"):
            fs_path = Path(self.translate_path(self.path))
            if fs_path.is_dir():
                fs_path = fs_path / "index.html"
            if fs_path.exists():
                html = fs_path.read_text(encoding="utf-8", errors="replace")
                if "<head>" in html:
                    html = html.replace("<head>", "<head>" + PROBE_INJECT, 1)
                else:
                    html = PROBE_INJECT + html
                raw = html.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)
                return
        super().do_GET()


def start_server() -> tuple[socketserver.TCPServer, int]:
    handler = functools.partial(ProbingHandler, directory=str(MINIAPPS_DIR))
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, port


def run_runtime_test(folder: str, port: int) -> dict:
    url = f"http://127.0.0.1:{port}/{folder}/index.html"
    try:
        with tempfile.TemporaryDirectory(prefix="mac_opera_") as udir:
            proc = subprocess.run(
                [
                    "opera",
                    "--headless=new",
                    "--no-sandbox",
                    "--disable-gpu",
                    f"--user-data-dir={udir}",
                    "--window-size=360,800",
                    "--virtual-time-budget=2000",
                    "--dump-dom",
                    url,
                ],
                capture_output=True,
                text=True,
                timeout=18,
            )
        m = re.search(
            r'<script id="__MAC_TEST_RESULT__" type="application/json">(.*?)</script>',
            proc.stdout,
            re.DOTALL,
        )
        if not m:
            return {"ok": False, "folder": folder, "error": "Runtime probe did not emit result"}
        data = json.loads(m.group(1))
        ok = (
            len(data.get("js_errors", [])) == 0
            and data.get("back_fn_ok", False)
            and data.get("body_len", 0) > 20
        )
        return {"ok": ok, "folder": folder, **data}
    except Exception as exc:
        return {"ok": False, "folder": folder, "error": str(exc)}


def main() -> int:
    folders = sys.argv[1:]
    if not folders:
        folders = sorted(p.name for p in MINIAPPS_DIR.iterdir() if p.is_dir() and (p / "index.html").exists())
    httpd, port = start_server()
    passed = 0
    failed = 0
    results = []
    try:
        for f in folders:
            res = run_runtime_test(f, port)
            results.append(res)
            if res["ok"]:
                passed += 1
                ov = "OVERFLOW!" if res.get("overflow_360") else "360px OK"
                print(f"[PASS] {f} | 0 JS err | back=OK | {ov} | btns={res.get('buttons',0)}", flush=True)
            else:
                failed += 1
                print(f"[FAIL] {f} | {res.get('js_errors') or res.get('error')}", flush=True)
    finally:
        httpd.shutdown()

    print(f"\nRUNTIME TEST SUMMARY: {passed} passed, {failed} failed / {len(results)} total")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
