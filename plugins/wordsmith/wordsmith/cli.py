from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from .compiler import compile_context, validate_compilation
from .corpus import INDEX_PATH, canonical_json, load_index, write_index
from .search import inspect_token, search


def _read_json(path: str | None) -> dict[str, Any]:
    if path and path != "-":
        return json.loads(Path(path).read_text(encoding="utf-8"))
    return json.load(sys.stdin)


def _emit(payload: dict[str, Any], compact: bool) -> None:
    if compact:
        print(json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
    else:
        print(json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="wordsmith", description="Deterministic Field Manual corpus search for agent-side prompt compilation.")
    parser.add_argument("--compact", action="store_true", help="Emit compact JSON.")
    sub = parser.add_subparsers(dest="command", required=True)
    search_parser = sub.add_parser("search", help="Execute a JSON search plan from a file or stdin.")
    search_parser.add_argument("plan", nargs="?", help="JSON plan file; omit or use - for stdin.")
    inspect_parser = sub.add_parser("inspect", help="Inspect a canonical token or alias.")
    inspect_parser.add_argument("token")
    inspect_parser.add_argument("--manual", dest="manual_id")
    context_parser = sub.add_parser("compile-context", help="Prepare bounded context and suggested axes without semantic selection.")
    context_parser.add_argument("input", nargs="?", help="JSON input file; omit or use - for stdin.")
    validate_parser = sub.add_parser("validate-compilation", help="Validate an agent-authored compilation envelope.")
    validate_parser.add_argument("input", nargs="?", help="JSON input file; omit or use - for stdin.")
    index_parser = sub.add_parser("index", help="Build or verify the governed corpus index.")
    index_parser.add_argument("action", choices=("build", "check", "stats"))
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "search":
            payload = search(_read_json(args.plan))
        elif args.command == "inspect":
            payload = inspect_token(args.token, manual_id=args.manual_id)
        elif args.command == "compile-context":
            payload = compile_context(_read_json(args.input))
        elif args.command == "validate-compilation":
            payload = validate_compilation(_read_json(args.input))
        elif args.action == "build":
            payload = write_index()
        elif args.action == "check":
            payload = load_index(verify=True)
        else:
            index = load_index(verify=True)
            payload = {
                "schema_version": index["schema_version"], "entry_count": index["entry_count"],
                "unique_canonical_token_count": index["unique_canonical_token_count"],
                "manuals": index["manuals"], "duplicate_canonical_tokens": index["duplicate_canonical_tokens"],
            }
        _emit(payload, args.compact)
        return 0
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        _emit({"error": str(exc), "command": args.command}, args.compact)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
