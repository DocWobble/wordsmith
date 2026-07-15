#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json

from prompt_workbench_core import make_hook_message, run_prompt_workbench


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the prompt workbench against a prompt.")
    parser.add_argument("--prompt", required=True, help="Raw prompt to enhance.")
    parser.add_argument("--cwd", default="", help="Optional cwd context.")
    parser.add_argument("--json", action="store_true", help="Emit full JSON result.")
    args = parser.parse_args()

    result = run_prompt_workbench(args.prompt, context={"cwd": args.cwd or None})
    if args.json:
        print(json.dumps(result.to_dict(), indent=2))
    else:
        print(make_hook_message(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
