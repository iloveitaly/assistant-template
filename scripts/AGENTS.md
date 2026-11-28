# Script index

Follow [Python guidance](../PYTHON.md) when editing Python scripts. Scripts are deterministic helpers; their presence does not authorize a workaround when a required integration fails.

| Path | Purpose |
|---|---|
| [cleanup_assistant_workspace.py](cleanup_assistant_workspace.py) | Remove known caches and temporary files |
| [validate_assistant_folder_links.py](validate_assistant_folder_links.py) | Check local Markdown links, inventories, naming, and cron prompt paths |

## Workspace maintenance

`just validate` checks assistant documents and all files covered by the folder inventories. It parses Markdown links, ignoring code examples; no SOP or external integration runs.

`just cleanup` removes `.DS_Store`, `__pycache__`, and `.pytest_cache` in assistant folders and temporary entries in `tmp/`. It leaves data files, generated client configurations, and MCP implementation folders intact. It does not terminate processes.

`just test-maintenance` runs offline regression checks for cleanup boundaries, document validation, and `PYTHON.md` instruction filtering using temporary fixtures.

## Instruction tooling

- [generate-python-instructions.sh](../.copier/generate-python-instructions.sh): Downloads upstream coding instruction sources and regenerates [PYTHON.md](../PYTHON.md) through [python-instructions.sed](../.copier/python-instructions.sed), retaining standalone script guidance while omitting the conflicting Git commit rule and web-app-only rules. Requires Bash and either HTTPie (`http`) or `curl`.
