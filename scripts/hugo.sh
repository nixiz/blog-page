#!/usr/bin/env bash
# Stack v4.0.4 needs standalone Dart Sass. Keep it local to this checkout.
set -euo pipefail
cd "$(dirname "$0")/.."
version=1.108.2
tools="$PWD/.tools/sass-$version"
case "$(uname -s)-$(uname -m)" in
  Darwin-arm64)
    platform=macos-arm64
    digest=95b1bbb13f0b38ba8aacefae45ef23f11271231d24fb57b1593c9e2adf65481c ;;
  Linux-x86_64)
    platform=linux-x64
    digest=32d2eb5b83cbc180fce9657ff3c57401a9006c59eccfe0bfdde0aa755a66d42f ;;
  *)
    command -v sass >/dev/null || { echo "Install Dart Sass $version and add sass to PATH." >&2; exit 1; }
    exec hugo "$@" ;;
esac

if [[ ! -x "$tools/dart-sass/sass" ]]; then
  mkdir -p "$tools"
  archive="$tools/dart-sass-$platform.tar.gz"
  curl -fsSL --retry 3 "https://github.com/sass/dart-sass/releases/download/$version/dart-sass-$version-$platform.tar.gz" -o "$archive"
  echo "$digest  $archive" | shasum -a 256 -c -
  tar -xzf "$archive" -C "$tools"
fi
export PATH="$tools/dart-sass:$PATH"
exec hugo "$@"
