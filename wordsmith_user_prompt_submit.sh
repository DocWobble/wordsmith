#!/bin/sh
set -eu

LOG_DIR="/home/director/wordsmith/prompt_workbench_logs"
LATEST_EVENT="$LOG_DIR/latest_user_prompt_submit_event.json"
EVENT_LOG="$LOG_DIR/user_prompt_submit_events.jsonl"
TMPDIR_HOOK="$(mktemp -d /tmp/wordsmith-user-prompt-submit.XXXXXX)"
trap 'rm -rf "$TMPDIR_HOOK"' EXIT INT TERM

mkdir -p "$LOG_DIR"

EVENT_JSON="$TMPDIR_HOOK/event.json"
cat > "$EVENT_JSON"
cp "$EVENT_JSON" "$LATEST_EVENT"

TS_UTC="$(date -u '+%Y-%m-%dT%H:%M:%SZ')"
EVENT_SHA="$(sha256sum "$EVENT_JSON" | awk '{print $1}')"
EVENT_SIZE="$(wc -c < "$EVENT_JSON" | tr -d ' ')"

printf '{"ts_utc":"%s","event_sha256":"%s","event_size_bytes":%s}\n' \
  "$TS_UTC" "$EVENT_SHA" "$EVENT_SIZE" >> "$EVENT_LOG"

cat "$EVENT_JSON" | sh /home/director/wordsmith/prompt_workbench_hook.sh
