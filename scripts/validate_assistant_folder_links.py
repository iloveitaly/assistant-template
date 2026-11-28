#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = ["cyclopts>=5.1,<6", "markdown-it-py>=3,<5", "pyyaml>=6,<7"]
# ///

"""Check assistant Markdown links, folder inventories, and cron prompt paths.

Usage: ./scripts/validate_assistant_folder_links.py

Markdown parsing includes reference links and ignores code examples. Checks are
local only: no SOP is invoked, integration contacted, or remote URL fetched.
Generated MCP files and MCP implementations are outside the validation scope.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from cyclopts import App
from markdown_it import MarkdownIt


WORKING_DIRECTORY = Path(__file__).resolve().parents[1]

DOCUMENT_FOLDERS = ("rules", "memories", "data", "sops", "scripts", "plans", ".agents/skills")

INVENTORY_SUFFIXES = {
    "rules": {".md"},
    "memories": {".md", ".json"},
    "data": {".md", ".json", ".jsonl"},
    "scripts": {".py", ".sh", ".swift"},
}

MARKDOWN_FILENAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\.md", re.VERBOSE)


def markdown_files(root: Path) -> list[Path]:
    files = list(root.glob("*.md"))
    for name in DOCUMENT_FOLDERS:
        files.extend((root / name).rglob("*.md"))
    return sorted(files)


def local_links(file: Path) -> list[tuple[int, Path]]:
    "Return local link targets and their containing Markdown block's line number"

    links = []
    for token in MarkdownIt().parse(file.read_text()):
        for child in token.children or []:
            href = child.attrGet("href") if child.type == "link_open" else None
            if child.type == "image":
                href = child.attrGet("src")
            if not href:
                continue
            target = urlsplit(href)
            if target.scheme not in ("", "file") or target.netloc or not target.path:
                continue
            path = Path(unquote(target.path))
            if target.scheme != "file":
                path = file.parent / path
            links.append(((token.map or [0])[0] + 1, path.resolve()))
    return links


def validate_folder(root: Path) -> list[str]:
    "Find missing local targets, unindexed files, naming drift, and missing prompts"

    root = root.resolve()
    errors = []
    documents = markdown_files(root)
    targets_by_file = {}
    for file in documents:
        targets = local_links(file)
        targets_by_file[file] = {target for _, target in targets}
        for line, target in targets:
            if not target.exists():
                errors.append(f"{file.relative_to(root)}:{line}: missing target {target}")
        if file.relative_to(root).parts[0] in ("rules", "memories", "sops"):
            if file.name != "AGENTS.md" and not MARKDOWN_FILENAME.fullmatch(file.name):
                errors.append(f"{file.relative_to(root)}: use a lowercase, hyphenated Markdown filename")
    for name, suffixes in INVENTORY_SUFFIXES.items():
        index = root / name / "AGENTS.md"
        if not index.is_file():
            errors.append(f"{name}/AGENTS.md: missing folder index")
            continue
        indexed = targets_by_file.get(index, set())
        for file in sorted((root / name).rglob("*")):
            if not file.is_file() or file == index or file.suffix not in suffixes:
                continue
            if file.resolve() not in indexed:
                errors.append(f"{name}/AGENTS.md: unindexed file {file.relative_to(root / name)}")
    config = root / "cron.yml"
    if config.is_file():
        for name, job in (yaml.safe_load(config.read_text()) or {}).items():
            if "prompt" in job and not (root / job["prompt"]).is_file():
                errors.append(f"cron.yml: {name}: missing prompt {job['prompt']}")
    return errors


def main() -> None:
    errors = validate_folder(WORKING_DIRECTORY)
    if errors:
        message = "\n".join(errors)
        print(f"\033[31m{message}\033[0m" if sys.stdout.isatty() else message)
        raise SystemExit(1)
    message = f"Validated {len(markdown_files(WORKING_DIRECTORY))} Markdown files, folder inventories, and cron prompts."
    print(f"\033[32m{message}\033[0m" if sys.stdout.isatty() else message)


app = App()
app.default(main)

if __name__ == "__main__":
    app()
