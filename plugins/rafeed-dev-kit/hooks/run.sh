#!/bin/sh
# picks python3 or python (Windows Git Bash) and runs the Rafeed hooks
DIR="$(cd "$(dirname "$0")" && pwd)"
if command -v python3 >/dev/null 2>&1; then exec python3 "$DIR/rafeed_hooks.py" "$@"; fi
if command -v python >/dev/null 2>&1; then exec python "$DIR/rafeed_hooks.py" "$@"; fi
exit 0
