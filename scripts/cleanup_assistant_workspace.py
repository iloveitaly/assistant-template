#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = ["cyclopts>=5.1,<6"]
# ///

"""Remove workspace caches and temporary files.

Usage: ./scripts/cleanup_assistant_workspace.py

Only assistant folders are searched for caches. MCP implementations and client
configuration are outside the cleanup scope.
"""

import shutil
import sys
from collections.abc import Iterator
from pathlib import Path

from cyclopts import App


WORKING_DIRECTORY = Path(__file__).resolve().parents[1]

CACHE_FOLDERS = ("rules", "memories", "guides", "data", "sops", "scripts", "tests", "plans", ".agents")

CACHE_NAMES = {".DS_Store", "__pycache__", ".pytest_cache"}


def cache_paths(directory: Path) -> Iterator[Path]:
    "Yield cache paths without following symlinks or entering cache directories"

    for path in directory.iterdir():
        if path.name in CACHE_NAMES:
            yield path
            continue
        if path.is_dir() and not path.is_symlink():
            yield from cache_paths(path)


def cleanup_workspace(root: Path) -> int:
    "Remove only known caches and temporary entries"

    targets = [path for path in root.iterdir() if path.name in CACHE_NAMES]
    for name in CACHE_FOLDERS:
        directory = root / name
        if directory.is_dir() and not directory.is_symlink():
            targets.extend(cache_paths(directory))
    temporary = root / "tmp"
    if temporary.is_dir() and not temporary.is_symlink():
        targets.extend(temporary.iterdir())
    for path in targets:
        if path.is_dir() and not path.is_symlink():
            shutil.rmtree(path)
            continue
        path.unlink()
    return len(targets)


def main() -> None:
    removed = cleanup_workspace(WORKING_DIRECTORY)
    message = f"Removed {removed} cache/temporary entries."
    print(f"\033[32m{message}\033[0m" if sys.stdout.isatty() else message)


app = App()
app.default(main)

if __name__ == "__main__":
    app()
