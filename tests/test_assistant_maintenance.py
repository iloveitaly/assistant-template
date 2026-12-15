#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = ["pytest>=8,<10", "cyclopts>=5.1,<6", "markdown-it-py>=3,<5"]
# ///

"Regression checks for cleanup boundaries and assistant document validation"

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]


def load_script(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


cleanup = load_script("cleanup_assistant_workspace")
validator = load_script("validate_assistant_folder_links")


def write(root: Path, name: str, content: str = "keep") -> Path:
    file = root / name
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(content)
    return file


def test_cleanup_preserves_runtime_and_user_files(tmp_path):
    kept = [
        "data/amazon/orders.jsonl",
        "guides/vendor-pricing.md",
        "rules/calendar.md", "mcps/server/.DS_Store", ".cursor/mcp.json",
    ]
    removed = ["tmp/export.json", "guides/.DS_Store", "scripts/__pycache__/cache.pyc", ".pytest_cache/state", ".DS_Store"]
    for name in kept + removed:
        write(tmp_path, name)
    cleanup.cleanup_workspace(tmp_path)
    assert all((tmp_path / name).read_text() == "keep" for name in kept)
    assert all(not (tmp_path / name).exists() for name in removed)
    assert cleanup.cleanup_workspace(tmp_path) == 0


def test_cleanup_does_not_follow_temporary_symlinks(tmp_path):
    external = write(tmp_path, "external/source.json")
    (tmp_path / "tmp").mkdir()
    (tmp_path / "tmp/link").symlink_to(external.parent, target_is_directory=True)
    cleanup.cleanup_workspace(tmp_path)
    assert external.read_text() == "keep"
    assert not (tmp_path / "tmp/link").exists()


def test_markdown_parser_checks_reference_links_and_ignores_examples(tmp_path):
    target = write(tmp_path, "some file.md")
    document = write(tmp_path, "README.md", """[Valid][source]

[source]: some%20file.md

```markdown
[Example](missing-example.md)
```

[Anchor](#scope)
[Remote](https://example.com/absent)
[Missing](absent.md)
""")
    links = validator.local_links(document)
    assert [path for _, path in links] == [target, tmp_path / "absent.md"]


def test_validator_detects_inventory_and_naming_drift(tmp_path):
    for folder in validator.INVENTORY_SUFFIXES:
        write(tmp_path, f"{folder}/AGENTS.md", "# Index\n")
    write(tmp_path, "memories/Unindexed.md", "# Context\n")
    errors = validator.validate_folder(tmp_path)
    assert any("unindexed file Unindexed.md" in error for error in errors)
    assert any("lowercase, hyphenated" in error for error in errors)


def test_validator_supports_delegated_subfolder_indexes(tmp_path):
    write(tmp_path, "rules/AGENTS.md", "# Index\n")
    write(tmp_path, "memories/AGENTS.md", "# Index\n")
    write(tmp_path, "guides/AGENTS.md", "# Index\n")
    write(tmp_path, "data/AGENTS.md", "[Costco](costco/AGENTS.md)\n")
    write(tmp_path, "data/costco/AGENTS.md", "[Online](online.jsonl)\n[Leak](../amazon/orders.jsonl)\n")
    write(tmp_path, "data/costco/online.jsonl", "{}\n")
    write(tmp_path, "data/amazon/orders.jsonl", "{}\n")
    write(tmp_path, "scripts/AGENTS.md", "[GitHub](github/AGENTS.md)\n")
    write(tmp_path, "scripts/github/AGENTS.md", "[List](list_prs.py)\n")
    write(tmp_path, "scripts/github/list_prs.py", "")
    write(tmp_path, "scripts/orphan/AGENTS.md", "# Unlinked\n")
    errors = validator.validate_folder(tmp_path)
    assert errors == [
        "data/AGENTS.md: unindexed file amazon/orders.jsonl",
        "scripts/AGENTS.md: unindexed file orphan/AGENTS.md",
    ]


def test_validator_enforces_guides_inventory_and_naming(tmp_path):
    for folder in validator.INVENTORY_SUFFIXES:
        write(tmp_path, f"{folder}/AGENTS.md", "# Index\n")
    write(tmp_path, "guides/AGENTS.md", "[Vendor pricing](vendor-pricing.md)\n")
    write(tmp_path, "guides/vendor-pricing.md", "# Vendor pricing\n")
    write(tmp_path, "guides/Bad_Guide.md", "# Bad name\n")
    errors = validator.validate_folder(tmp_path)
    assert errors == [
        "guides/Bad_Guide.md: use a lowercase, hyphenated Markdown filename",
        "guides/AGENTS.md: unindexed file Bad_Guide.md",
    ]


def test_validator_allows_absent_guides_folder_but_requires_index_when_present(tmp_path):
    for folder in validator.INVENTORY_SUFFIXES:
        if folder != "guides":
            write(tmp_path, f"{folder}/AGENTS.md", "# Index\n")
    assert validator.validate_folder(tmp_path) == []

    write(tmp_path, "guides/vendor-pricing.md", "# Vendor pricing\n")
    assert validator.validate_folder(tmp_path) == ["guides/AGENTS.md: missing folder index"]


def test_python_instructions_filter_excludes_app_rules():
    source = """Use pathlib and explicit types.
- **NEVER** git commit changes. Always let me run any git commands which are not read-only.
- Use `pytest` to run tests.
  - Initially run `pytest --ignore=tests/integration` then only run `pytest tests/integration`
  - When debugging integration tests look at `$PLAYWRIGHT_RESULT_DIRECTORY`.
- Do not attempt to create or run database migrations. Pause your work and let me know you need a migration run.
  - If you receive errors about missing migrations, missing tables, database connectivity, etc, stop your work and let me know.
* Never edit or create any files in `migrations/versions/`
* **IMPORTANT** never edit app/generated/ files. These are autogenerated.
* Use SQLAlchemy for generating any SQL queries.
* Use structured logs. This object can be found at `from app import log`.
### Package Management
- Use `uv add` to add python packages.
### Typing
Use modern types.
## Standalone Python Scripts
Declare inline dependencies.
"""
    filtered = subprocess.run(
        ["sed", "-f", str(ROOT / ".copier/python-instructions.sed")],
        input=source,
        text=True,
        capture_output=True,
        check=True,
    ).stdout
    assert "Use pathlib and explicit types." in filtered
    assert "Use `pytest` to run tests." in filtered
    assert "### Typing\nUse modern types." in filtered
    assert "Declare inline dependencies." in filtered
    assert "Configure the logger with `structlog_config`" in filtered
    for excluded in (
        "git commit",
        "tests/integration",
        "PLAYWRIGHT_RESULT_DIRECTORY",
        "migrations",
        "app/generated",
        "SQLAlchemy",
        "from app import log",
        "uv add",
    ):
        assert excluded not in filtered
        assert excluded not in (ROOT / "PYTHON.md").read_text()


def test_copier_answers_file_matches_template():
    "Keep Copier answers path aligned with root .copier-answers.yml.jinja"

    copier_config = ROOT / "copier.yml"
    if not copier_config.is_file():
        pytest.skip("copier.yml only exists in assistant-template")
    lines = [line.strip() for line in copier_config.read_text().splitlines()]
    assert "_answers_file: .copier-answers.yml" in lines
    assert (ROOT / ".copier-answers.yml.jinja").is_file()


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, *sys.argv[1:]]))
