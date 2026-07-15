#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path


HOOKS_PATH = Path.home() / ".codex" / "hooks.json"
HOOK_COMMAND = f"python3 {Path(__file__).resolve().parents[1] / 'optional-hooks' / 'user_prompt_submit.py'}"
LEGACY_MARKERS = ("/wordsmith/prompt_workbench_hook.sh", "wordsmith_user_prompt_submit.sh")


def _load() -> dict:
    if not HOOKS_PATH.exists():
        return {"hooks": {}}
    return json.loads(HOOKS_PATH.read_text(encoding="utf-8"))


def _entries(payload: dict) -> list:
    hooks = payload.setdefault("hooks", {})
    return hooks.setdefault("UserPromptSubmit", [])


def _is_wordsmith(entry: object) -> bool:
    text = json.dumps(entry, sort_keys=True)
    return HOOK_COMMAND in text or any(marker in text for marker in LEGACY_MARKERS)


def _write(payload: dict) -> None:
    HOOKS_PATH.parent.mkdir(parents=True, exist_ok=True)
    if HOOKS_PATH.exists():
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        shutil.copy2(HOOKS_PATH, HOOKS_PATH.with_name(f"hooks.json.wordsmith-backup-{stamp}"))
    HOOKS_PATH.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Explicitly enable, disable, or inspect the optional Wordsmith hook.")
    parser.add_argument("action", choices=("enable", "disable", "status"))
    args = parser.parse_args()
    payload = _load()
    entries = _entries(payload)
    matches = [entry for entry in entries if _is_wordsmith(entry)]
    if args.action == "status":
        print(json.dumps({"enabled": any(HOOK_COMMAND in json.dumps(entry) for entry in matches), "matching_entries": matches}, indent=2))
        return 0
    entries[:] = [entry for entry in entries if not _is_wordsmith(entry)]
    if args.action == "enable":
        entries.append({"hooks": [{"type": "command", "command": HOOK_COMMAND}]})
    if not entries:
        payload["hooks"].pop("UserPromptSubmit", None)
    _write(payload)
    print(f"Wordsmith UserPromptSubmit {'enabled' if args.action == 'enable' else 'disabled'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
