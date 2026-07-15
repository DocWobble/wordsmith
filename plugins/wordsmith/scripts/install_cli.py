#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
from pathlib import Path


SOURCE = (Path(__file__).resolve().parents[1] / "bin" / "wordsmith").resolve()
TARGET = Path.home() / ".local" / "bin" / "wordsmith"


def main() -> int:
    parser = argparse.ArgumentParser(description="Install or inspect the Wordsmith CLI symlink.")
    parser.add_argument("action", choices=("install", "remove", "status"), nargs="?", default="install")
    args = parser.parse_args()
    if args.action == "status":
        print({"target": str(TARGET), "exists": TARGET.exists() or TARGET.is_symlink(), "source": str(SOURCE), "matches": TARGET.is_symlink() and TARGET.resolve() == SOURCE})
        return 0
    if args.action == "remove":
        if TARGET.is_symlink() and TARGET.resolve() == SOURCE:
            TARGET.unlink()
        print(f"Wordsmith CLI removed: {TARGET}")
        return 0
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    if TARGET.exists() or TARGET.is_symlink():
        if TARGET.is_symlink() and TARGET.resolve() == SOURCE:
            print(f"Wordsmith CLI already installed: {TARGET}")
            return 0
        raise SystemExit(f"refusing to replace unrelated path: {TARGET}")
    os.symlink(SOURCE, TARGET)
    print(f"Wordsmith CLI installed: {TARGET} -> {SOURCE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
