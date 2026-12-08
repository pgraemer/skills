#!/usr/bin/env bash
# Starts the talk: local server with the agent status endpoint, then deck and prompter.
set -euo pipefail
cd "$(dirname "$0")"
PORT="${PORT:-8042}"
BASE="http://localhost:$PORT"

python3 server.py "$PORT" &
SERVER=$!
trap 'kill "$SERVER" 2>/dev/null' EXIT

for _ in $(seq 1 30); do
  curl -s -o /dev/null "$BASE/status" && break
  sleep 0.2
done
curl -s -o /dev/null "$BASE/status" || { echo "server did not start on port $PORT" >&2; exit 1; }

open "$BASE/index.html"
open "$BASE/prompt.html"

echo "deck:      $BASE/index.html   (move this tab to the projector)"
echo "prompter:  $BASE/prompt.html"
echo "agent reports arrive below; Ctrl+C stops the talk server"
wait "$SERVER"
