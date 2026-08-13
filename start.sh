#!/usr/bin/env bash
set -Eeuo pipefail
cd "$(dirname "$0")"
PORT="${PORT:-8765}"
python -m pip install --disable-pip-version-check -q -r requirements.txt
pkill -f "uvicorn.*--port $PORT" 2>/dev/null || true
sleep 1
exec python -m uvicorn app:app --host 0.0.0.0 --port "$PORT" --workers 1 --timeout-keep-alive 5
