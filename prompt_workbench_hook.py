#!/usr/bin/env python3
from __future__ import annotations

import argparse
import base64
import json
import sys
from pathlib import Path
from typing import Any

from prompt_workbench_core import (
    apply_selected_token_overrides,
    build_textgen_rerank_tasks,
    extract_prompt_from_event,
    extract_last_assistant_message_from_event,
    make_hook_message,
    parse_textgen_rerank_task_response,
    run_prompt_workbench,
    write_result_log,
    WORKBENCH_SCOPE_ROOT,
)


def read_stdin_json() -> dict[str, Any]:
    raw = sys.stdin.read()
    if not raw.strip():
        return {}
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return {"_raw": raw, "_parse_error": "json_decode_error"}
    return data if isinstance(data, dict) else {"_raw": raw}


def read_json_file(path: str) -> dict[str, Any]:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def read_response_lines(path: str) -> dict[str, str]:
    responses: dict[str, str] = {}
    response_path = Path(path)
    if not response_path.exists():
        return responses
    for line in response_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            task_id, payload_b64 = line.split("\t", 1)
        except ValueError:
            continue
        try:
            decoded = base64.b64decode(payload_b64.encode("ascii"), validate=True).decode("utf-8")
        except (ValueError, UnicodeDecodeError):
            continue
        responses[task_id] = decoded
    return responses


def build_context(event: dict[str, Any]) -> dict[str, Any]:
    return {
        "cwd": event.get("cwd"),
        "session_id": event.get("session_id"),
        "turn_id": event.get("turn_id"),
        "hook_event_name": event.get("hook_event_name") or event.get("hookEventName") or "UserPromptSubmit",
        "last_assistant_message": extract_last_assistant_message_from_event(event),
    }


def event_is_in_scope(event: dict[str, Any]) -> bool:
    cwd_value = event.get("cwd")
    if isinstance(cwd_value, str) and cwd_value.strip():
        try:
            cwd_path = Path(cwd_value).expanduser().resolve(strict=False)
            cwd_path.relative_to(WORKBENCH_SCOPE_ROOT)
        except (OSError, ValueError):
            return False
    return True


def run_default(event: dict[str, Any]) -> int:
    raw_prompt = extract_prompt_from_event(event)
    if not raw_prompt:
        json.dump({"continue": True}, sys.stdout)
        return 0

    if not event_is_in_scope(event):
        json.dump({"continue": True}, sys.stdout)
        return 0

    context = build_context(event)
    result = run_prompt_workbench(raw_prompt, context=context)
    payload = result.to_dict()
    payload["event_excerpt"] = {
        "cwd": context["cwd"],
        "session_id": context["session_id"],
        "turn_id": context["turn_id"],
    }
    write_result_log(payload)
    json.dump({"continue": True, "systemMessage": make_hook_message(result)}, sys.stdout)
    return 0


def run_prepare(event_path: str) -> int:
    event = read_json_file(event_path)
    raw_prompt = extract_prompt_from_event(event)
    if not raw_prompt or not event_is_in_scope(event):
        json.dump({"skip": True}, sys.stdout)
        return 0
    context = build_context(event)
    result = run_prompt_workbench(raw_prompt, context=context)
    plan = {
        "skip": False,
        "raw_prompt": raw_prompt,
        "context": context,
        "tasks": build_textgen_rerank_tasks(result),
    }
    json.dump(plan, sys.stdout)
    return 0


def run_emit_tasks(plan_path: str) -> int:
    plan = read_json_file(plan_path)
    tasks = plan.get("tasks")
    if not isinstance(tasks, list):
        return 0
    for task in tasks:
        if not isinstance(task, dict):
            continue
        task_id = task.get("task_id")
        payload = task.get("payload")
        if not isinstance(task_id, str) or not isinstance(payload, dict):
            continue
        payload_b64 = base64.b64encode(json.dumps(payload, ensure_ascii=True).encode("utf-8")).decode("ascii")
        sys.stdout.write(f"{task_id}\t{payload_b64}\n")
    return 0


def run_finalize(plan_path: str, responses_path: str) -> int:
    plan = read_json_file(plan_path)
    if plan.get("skip") is True:
        json.dump({"continue": True}, sys.stdout)
        return 0
    raw_prompt = plan.get("raw_prompt")
    context = plan.get("context")
    tasks = plan.get("tasks")
    if not isinstance(raw_prompt, str) or not isinstance(context, dict):
        json.dump({"continue": True}, sys.stdout)
        return 0
    result = run_prompt_workbench(raw_prompt, context=context)
    overrides: dict[str, list[str]] = {}
    selection_debug: list[str] = []
    response_map = read_response_lines(responses_path)
    if isinstance(tasks, list):
        for task in tasks:
            if not isinstance(task, dict):
                continue
            task_id = task.get("task_id")
            if not isinstance(task_id, str):
                continue
            response_text = response_map.get(task_id)
            if not response_text:
                continue
            parsed = parse_textgen_rerank_task_response(task, response_text)
            if not parsed:
                continue
            layer, tokens, debug = parsed
            overrides[layer] = tokens
            selection_debug.append(debug)

    result = apply_selected_token_overrides(result, overrides, selection_debug)
    payload = result.to_dict()
    payload["event_excerpt"] = {
        "cwd": context.get("cwd"),
        "session_id": context.get("session_id"),
        "turn_id": context.get("turn_id"),
    }
    write_result_log(payload)
    json.dump({"continue": True, "systemMessage": make_hook_message(result)}, sys.stdout)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Prompt workbench hook entrypoint.")
    parser.add_argument("--prepare", help="Read an event JSON file and emit a rerank plan.")
    parser.add_argument("--emit-tasks", dest="emit_tasks", help="Read a plan JSON file and emit task payloads.")
    parser.add_argument("--finalize", nargs=2, metavar=("PLAN_JSON", "RESPONSES_TSV"), help="Finalize from plan and textgen responses.")
    args = parser.parse_args()

    if args.prepare:
        return run_prepare(args.prepare)
    if args.emit_tasks:
        return run_emit_tasks(args.emit_tasks)
    if args.finalize:
        return run_finalize(args.finalize[0], args.finalize[1])

    event = read_stdin_json()
    return run_default(event)


if __name__ == "__main__":
    raise SystemExit(main())
