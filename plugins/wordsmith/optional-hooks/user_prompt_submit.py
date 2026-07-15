#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN_ROOT))

from wordsmith.compiler import compile_context


def _content(item: object) -> str:
    if isinstance(item, str):
        return item
    if isinstance(item, list):
        return "\n".join(_content(part) for part in item)
    if isinstance(item, dict):
        return _content(item.get("text") or item.get("content") or "")
    return ""


def main() -> int:
    event = json.load(sys.stdin)
    messages = event.get("messages") or event.get("conversation") or event.get("items") or []
    user_messages = [_content(item.get("content")) for item in messages if isinstance(item, dict) and item.get("role") == "user"]
    assistant_messages = [_content(item.get("content")) for item in messages if isinstance(item, dict) and item.get("role") == "assistant"]
    raw_prompt = user_messages[-1] if user_messages else _content(event.get("prompt") or event.get("user_prompt"))
    context = compile_context({
        "prompt": raw_prompt,
        "context": {
            "prior_assistant_message": assistant_messages[-1] if assistant_messages else "",
            "cwd": event.get("cwd") or "",
            "declared_authorities": [],
        },
    })
    message = (
        "[WORDSMITH OPT-IN]\n"
        "The user enabled manual Wordsmith routing. Preserve the raw prompt below, invoke the Wordsmith skill, "
        "search iteratively, and perform semantic compilation agent-side. Do not treat suggested axes as selected tokens.\n\n"
        + json.dumps(context, ensure_ascii=False, sort_keys=True)
    )
    print(json.dumps({"systemMessage": message}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
