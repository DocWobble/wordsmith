#!/bin/sh
set -eu

TMPDIR_HOOK="$(mktemp -d /tmp/prompt-workbench-hook.XXXXXX)"
trap 'rm -rf "$TMPDIR_HOOK"' EXIT INT TERM
WORDSMITH_RELAY_URL="${PROMPT_WORKBENCH_RELAY_URL:-http://127.0.0.1:9998/v1/completions}"
LOG_DIR="/home/director/wordsmith/prompt_workbench_logs"
LATEST_EVENT="$LOG_DIR/latest_user_prompt_submit_event.json"
EVENT_LOG="$LOG_DIR/user_prompt_submit_events.jsonl"

EVENT_JSON="$TMPDIR_HOOK/event.json"
PLAN_JSON="$TMPDIR_HOOK/plan.json"
TASKS_TSV="$TMPDIR_HOOK/tasks.tsv"
RESPONSES_TSV="$TMPDIR_HOOK/responses.tsv"

mkdir -p "$LOG_DIR"
cat > "$EVENT_JSON"
cp "$EVENT_JSON" "$LATEST_EVENT"

TS_UTC="$(date -u '+%Y-%m-%dT%H:%M:%SZ')"
EVENT_SHA="$(sha256sum "$EVENT_JSON" | awk '{print $1}')"
EVENT_SIZE="$(wc -c < "$EVENT_JSON" | tr -d ' ')"
printf '{"ts_utc":"%s","event_sha256":"%s","event_size_bytes":%s}\n' \
  "$TS_UTC" "$EVENT_SHA" "$EVENT_SIZE" >> "$EVENT_LOG"

PROMPT_WORKBENCH_ENABLE_TEXTGEN=0 /usr/bin/python3 /home/director/wordsmith/prompt_workbench_hook.py --prepare "$EVENT_JSON" > "$PLAN_JSON"

if grep -q '"skip": true' "$PLAN_JSON"; then
  printf '%s' '{"continue": true}'
  exit 0
fi

/usr/bin/python3 /home/director/wordsmith/prompt_workbench_hook.py --emit-tasks "$PLAN_JSON" > "$TASKS_TSV"
: > "$RESPONSES_TSV"

if [ -s "$TASKS_TSV" ]; then
  TAB="$(printf '\t')"
  while IFS="$TAB" read -r TASK_ID PAYLOAD_B64; do
    [ -n "$TASK_ID" ] || continue
    PAYLOAD_JSON="$(printf '%s' "$PAYLOAD_B64" | base64 -d)"
    RESPONSE_JSON="$(printf '%s' "$PAYLOAD_JSON" | curl -fsS "$WORDSMITH_RELAY_URL" -H 'Content-Type: application/json' --data-binary @- || true)"
    [ -n "$RESPONSE_JSON" ] || continue
    RESPONSE_B64="$(printf '%s' "$RESPONSE_JSON" | base64 | tr -d '\n')"
    printf '%s\t%s\n' "$TASK_ID" "$RESPONSE_B64" >> "$RESPONSES_TSV"
  done < "$TASKS_TSV"
fi

PROMPT_WORKBENCH_ENABLE_TEXTGEN=0 /usr/bin/python3 /home/director/wordsmith/prompt_workbench_hook.py --finalize "$PLAN_JSON" "$RESPONSES_TSV"
