#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -m venv .venv-linux
.venv-linux/bin/python -m pip install --only-binary=:all: -r requirements.txt
.venv-linux/bin/python -m pip check
archive=cache/rojo-7.7.1-linux-x86_64.zip
mkdir -p cache
if [[ ! -f "$archive" ]]; then
    curl -fL --retry 2 -o "$archive.part" https://github.com/rojo-rbx/rojo/releases/download/v7.7.1/rojo-7.7.1-linux-x86_64.zip
    mv "$archive.part" "$archive"
fi
printf '%s  %s\n' 00feb4fa0829a1dd72b49df2639da519a352bfe13cadcd83969e2ba2bb5693c4 "$archive" | sha256sum -c -
unzip -o "$archive" rojo -d .venv-linux/bin
.venv-linux/bin/rojo --version
for tool in node zstd git; do
    command -v "$tool" >/dev/null || { echo "Missing $tool" >&2; exit 1; }
done
