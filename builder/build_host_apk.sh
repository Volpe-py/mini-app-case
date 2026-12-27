#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TOOLCHAIN="$HOME/.local/android-toolchain"
export JAVA_HOME="$TOOLCHAIN/jdk17"
export ANDROID_HOME="$TOOLCHAIN/sdk"
export ANDROID_SDK_ROOT="$ANDROID_HOME"
export PATH="$JAVA_HOME/bin:$TOOLCHAIN/gradle-8.5/bin:$ANDROID_HOME/platform-tools:$PATH"

cd "$ROOT/host-android"
gradle assembleRelease --no-daemon

APK_SRC="$ROOT/host-android/app/build/outputs/apk/release/app-release.apk"
APK_OUT="$ROOT/dist/MiniAppCase-v1.0.0.apk"
mkdir -p "$ROOT/dist"
cp "$APK_SRC" "$APK_OUT"

"$ANDROID_HOME/build-tools/34.0.0/apksigner" verify --print-certs "$APK_OUT"
echo "HOST_APK_READY=$APK_OUT"
ls -lh "$APK_OUT"
