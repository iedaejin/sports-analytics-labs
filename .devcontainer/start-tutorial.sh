#!/usr/bin/env bash
set -euo pipefail
repo_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
log_file="${TMPDIR:-/tmp}/sports-analytics-tutorial.log"
if curl --fail --silent --output /dev/null http://127.0.0.1:4200/; then
  echo "Tutorial already running on port 4200."
  exit 0
fi
nohup quarto preview "$repo_dir/interactive" --host 0.0.0.0 --port 4200 --no-browser >"$log_file" 2>&1 </dev/null &
tutorial_pid=$!
for attempt in {1..30}; do
  if curl --fail --silent --output /dev/null http://127.0.0.1:4200/; then
    echo "Tutorial ready: open the forwarded port 4200 in the Ports tab."
    exit 0
  fi
  if ! kill -0 "$tutorial_pid" 2>/dev/null; then
    cat "$log_file"
    exit 1
  fi
  sleep 1
done
echo "Tutorial is still starting. See $log_file, or run: quarto preview interactive --host 0.0.0.0 --port 4200 --no-browser"
exit 1
