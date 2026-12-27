#!/usr/bin/env python3
"""Automated quality validator for Mini App Case modules (HTML/CSS/JS/Manifest/Offline/BackButton)."""

from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MINIAPPS_DIR = PROJECT_ROOT / "miniapps"
CDN_RE = re.compile(r"https?://(?:cdn\.|unpkg\.com|cdnjs\.|fonts\.googleapis\.com|jsdelivr\.net)", re.I)


class ScriptStyleExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._in_tag: str | None = None
        self.scripts: list[str] = []
        self.styles: list[str] = []
        self.has_viewport = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t in ("script", "style"):
            self._in_tag = t
        elif t == "meta":
            ad = {k.lower(): (v or "").lower() for k, v in attrs}
            if ad.get("name") == "viewport":
                self.has_viewport = True

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == self._in_tag:
            self._in_tag = None

    def handle_data(self, data: str) -> None:
        if self._in_tag == "script":
            self.scripts.append(data)
        elif self._in_tag == "style":
            self.styles.append(data)


def check_balanced_braces(code: str) -> bool:
    """Lightweight string/comment-aware brace balance check for JS/CSS."""
    depth = 0
    in_str: str | None = None
    in_line_comment = False
    in_block_comment = False
    i = 0
    n = len(code)
    while i < n:
        ch = code[i]
        nxt = code[i + 1] if i + 1 < n else ""
        if in_line_comment:
            if ch == "\n":
                in_line_comment = False
            i += 1
            continue
        if in_block_comment:
            if ch == "*" and nxt == "/":
                in_block_comment = False
                i += 2
                continue
            i += 1
            continue
        if in_str:
            if ch == "\\":
                i += 2
                continue
            if ch == in_str:
                in_str = None
            i += 1
            continue
        if ch == "/" and nxt == "/":
            in_line_comment = True
            i += 2
            continue
        if ch == "/" and nxt == "*":
            in_block_comment = True
            i += 2
            continue
        if ch in ("'", '"', "`"):
            in_str = ch
            i += 1
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                return False
        i += 1
    return depth == 0 and in_str is None


def verify_app(folder_name: str) -> tuple[bool, list[str], dict]:
    app_dir = MINIAPPS_DIR / folder_name
    issues: list[str] = []
    stats: dict = {"folder": folder_name}

    mf_path = app_dir / "manifest.json"
    html_path = app_dir / "index.html"
    if not mf_path.exists():
        return False, ["manifest.json missing"], stats
    if not html_path.exists():
        return False, ["index.html missing"], stats

    manifest = json.loads(mf_path.read_text(encoding="utf-8"))
    html = html_path.read_text(encoding="utf-8", errors="replace")
    stats["bytes"] = len(html)
    stats["lines"] = len(html.splitlines())
    stats["name"] = manifest.get("name", folder_name)

    if len(html) < 4000:
        issues.append(f"index.html too small ({len(html)}B) — likely incomplete/truncated")
    if "<!doctype html>" not in html[:200].lower():
        issues.append("Missing <!DOCTYPE html> header")
    if "</html>" not in html[-250:].lower():
        issues.append("Missing closing </html> (possibly truncated)")
    if CDN_RE.search(html):
        issues.append("Contains external CDN link (must be 100% offline-first)")

    parser = ScriptStyleExtractor()
    parser.feed(html)
    if not parser.has_viewport:
        issues.append("Missing mobile viewport meta tag")

    full_js = "\n".join(parser.scripts)
    full_css = "\n".join(parser.styles)
    if len(full_js) < 1200:
        issues.append(f"JS logic too small ({len(full_js)}B)")
    if len(full_css) < 600:
        issues.append(f"CSS styling too small ({len(full_css)}B)")
    if "MACAppBack" not in full_js:
        issues.append("Missing window.MACAppBack back-button handler")
    if "MACBridge" not in full_js and "localStorage" not in full_js:
        issues.append("Missing persistent storage layer")
    if not check_balanced_braces(full_css):
        issues.append("Unbalanced CSS braces")

    return len(issues) == 0, issues, stats


def main() -> int:
    folders = sys.argv[1:]
    if not folders:
        print("Usage: verify_batch.py <folder1> [folder2 ...]", file=sys.stderr)
        return 1
    all_ok = True
    for f in folders:
        ok, issues, stats = verify_app(f)
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {f} ({stats.get('name', '?')}) — {stats.get('lines', 0)} lines, {stats.get('bytes', 0)}B")
        for iss in issues:
            print(f"   ! {iss}")
        if not ok:
            all_ok = False
    return 0 if all_ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
