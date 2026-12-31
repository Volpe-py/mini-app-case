#!/usr/bin/env python3
"""Mini App Case (.macpkg) Packager, Validator, Registry & Build-State Updater."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MINIAPPS_DIR = PROJECT_ROOT / "miniapps"
DIST_PKGS_DIR = PROJECT_ROOT / "dist" / "packages"
REGISTRY_PATH = PROJECT_ROOT / "registry.json"
BUILD_STATE_PATH = PROJECT_ROOT / "build_state.json"

REQUIRED_MANIFEST_KEYS = [
    "id",
    "number",
    "name",
    "mythological_meaning",
    "category",
    "version",
    "short_description",
    "description",
    "features",
    "changelog",
    "theme_dna",
    "permissions",
    "entry_point",
    "icon_svg",
]

CDN_PATTERN = re.compile(r"https?://(?:cdn\.|unpkg\.com|cdnjs\.|fonts\.googleapis\.com)", re.I)


def validate_app_dir(app_dir: Path) -> tuple[dict, list[str]]:
    errors: list[str] = []
    manifest_path = app_dir / "manifest.json"
    if not manifest_path.exists():
        return {}, [f"Missing manifest.json in {app_dir}"]

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return {}, [f"Invalid JSON in manifest.json: {exc}"]

    for key in REQUIRED_MANIFEST_KEYS:
        if key not in manifest:
            errors.append(f"manifest.json missing required key: {key}")

    entry = manifest.get("entry_point", "index.html")
    entry_path = app_dir / entry
    if not entry_path.exists():
        errors.append(f"Missing entry_point: {entry}")

    if not isinstance(manifest.get("features"), list) or len(manifest["features"]) < 3:
        errors.append("manifest.json must list at least 3 unique features (5+ standard).")

    if "<svg" not in str(manifest.get("icon_svg", "")):
        errors.append("manifest.json icon_svg must contain valid inline <svg> markup.")

    # Check HTML/JS/CSS files for offline-first compliance & non-empty content
    total_code_bytes = 0
    for fpath in app_dir.rglob("*"):
        if fpath.is_file() and fpath.suffix.lower() in {".html", ".js", ".css"}:
            txt = fpath.read_text(encoding="utf-8", errors="replace")
            total_code_bytes += len(txt)
            if CDN_PATTERN.search(txt):
                errors.append(f"External CDN reference found in {fpath.name} (must be offline-first).")

    if total_code_bytes < 2500:
        errors.append(f"Total app code size too small ({total_code_bytes} bytes); looks like a stub.")

    if entry_path.exists():
        html = entry_path.read_text(encoding="utf-8", errors="replace")
        if "viewport" not in html.lower():
            errors.append("index.html missing mobile viewport meta tag.")

    app_js = app_dir / "app.js"
    if app_js.exists():
        js = app_js.read_text(encoding="utf-8", errors="replace")
        if "MACAppBack" not in js:
            errors.append("app.js should define window.MACAppBack for clean back-button navigation.")

    return manifest, errors


def package_app(app_dir: Path) -> dict:
    manifest, errors = validate_app_dir(app_dir)
    if errors:
        raise ValueError(f"Validation failed for {app_dir.name}:\n - " + "\n - ".join(errors))

    app_id = str(manifest["id"])
    version = str(manifest["version"])
    DIST_PKGS_DIR.mkdir(parents=True, exist_ok=True)
    pkg_name = f"{app_id}.macpkg"
    pkg_path = DIST_PKGS_DIR / pkg_name

    # Deterministic zip creation
    with zipfile.ZipFile(pkg_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for file_path in sorted(app_dir.rglob("*")):
            if file_path.is_file() and not file_path.name.startswith("."):
                rel = file_path.relative_to(app_dir).as_posix()
                zf.write(file_path, arcname=rel)

    sha = hashlib.sha256(pkg_path.read_bytes()).hexdigest()
    size_bytes = pkg_path.stat().st_size

    entry = {
        "id": app_id,
        "number": int(manifest["number"]),
        "name": manifest["name"],
        "mythological_meaning": manifest["mythological_meaning"],
        "category": manifest["category"],
        "version": version,
        "build": int(manifest.get("build", 1)),
        "short_description": manifest["short_description"],
        "description": manifest["description"],
        "features": manifest["features"],
        "changelog": manifest["changelog"],
        "theme_dna": manifest["theme_dna"],
        "permissions": manifest.get("permissions", []),
        "icon_svg": manifest["icon_svg"],
        "package_path": f"dist/packages/{pkg_name}",
        "sha256": sha,
        "size_bytes": size_bytes,
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    return entry


def update_registry_and_state(entries: list[dict]) -> None:
    if REGISTRY_PATH.exists():
        reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    else:
        reg = {
            "schema_version": 1,
            "host_name": "Mini App Case",
            "host_version": "1.0.0",
            "repo": "Volpe-py/mini-app-case",
            "branch": "main",
            "apps": [],
        }

    reports_path = PROJECT_ROOT / "reports.json"
    app_tests = {}
    if reports_path.exists():
        try:
            app_tests = json.loads(reports_path.read_text(encoding="utf-8")).get("app_tests", {})
        except Exception:
            app_tests = {}

    by_id = {a["id"]: a for a in reg.get("apps", [])}
    for e in entries:
        prev = by_id.get(e["id"], {})
        if e["id"] in app_tests:
            e["test_report"] = app_tests[e["id"]]
        elif "test_report" in prev:
            e["test_report"] = prev["test_report"]
        by_id[e["id"]] = e

    sorted_apps = sorted(by_id.values(), key=lambda x: (int(x.get("number", 999)), x["id"]))
    reg["apps"] = sorted_apps
    reg["updated_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    REGISTRY_PATH.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if BUILD_STATE_PATH.exists():
        st = json.loads(BUILD_STATE_PATH.read_text(encoding="utf-8"))
    else:
        st = {"project": "Mini App Case", "phase": "FAZ_2", "host_apk_built": True, "apps": {}}

    for e in entries:
        st.setdefault("apps", {})[e["id"]] = {
            "number": e["number"],
            "name": e["name"],
            "version": e["version"],
            "status": "published",
            "sha256": e["sha256"][:16],
            "size_bytes": e["size_bytes"],
            "updated_at": e["updated_at"],
        }
    st["completed_count"] = len([v for v in st.get("apps", {}).values() if v.get("status") == "published"])
    st["updated_at"] = reg["updated_at"]
    BUILD_STATE_PATH.write_text(json.dumps(st, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def git_push(message: str) -> None:
    subprocess.run(["git", "add", "registry.json", "build_state.json", "dist/packages", "miniapps", "builder", "docs"], cwd=PROJECT_ROOT, check=True)
    status = subprocess.run(["git", "status", "--porcelain"], cwd=PROJECT_ROOT, capture_output=True, text=True)
    if not status.stdout.strip():
        print("No git changes to commit.")
        return
    subprocess.run(["git", "commit", "-m", message], cwd=PROJECT_ROOT, check=True)
    subprocess.run(["git", "push", "origin", "main"], cwd=PROJECT_ROOT, check=True)
    print("Pushed to GitHub origin/main.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Package Mini App Case modules (.macpkg) and update registry.json")
    parser.add_argument("app_ids", nargs="*", help="Specific miniapps/<dir> names to package (omit with --all)")
    parser.add_argument("--all", action="store_true", help="Package all directories under miniapps/")
    parser.add_argument("--push", action="store_true", help="Commit and push updates to GitHub")
    parser.add_argument("--message", default="chore: update miniapp packages and registry", help="Git commit message")
    args = parser.parse_args()

    targets: list[Path] = []
    if args.all:
        targets = sorted(p for p in MINIAPPS_DIR.iterdir() if p.is_dir() and (p / "manifest.json").exists())
    else:
        for aid in args.app_ids:
            p = MINIAPPS_DIR / aid
            if not p.is_dir():
                print(f"Not found: {p}", file=sys.stderr)
                return 1
            targets.append(p)

    if not targets:
        print("No miniapps specified or found.", file=sys.stderr)
        return 1

    entries: list[dict] = []
    for t in targets:
        entry = package_app(t)
        entries.append(entry)
        print(f"PACKAGED [{entry['number']:03d}] {entry['name']} ({entry['id']}) v{entry['version']} -> {entry['size_bytes']}B sha256={entry['sha256'][:12]}")

    update_registry_and_state(entries)
    if args.push:
        git_push(args.message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
