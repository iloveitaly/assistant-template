# Assistant Workspace Template

A template for creating agentic AI assistant workspaces, designed for use with OpenCode, Claude Code, Cursor, Codex, Antigravity, and other LLM developer environments.

GitHub Repository: [https://github.com/iloveitaly/assistant-template](https://github.com/iloveitaly/assistant-template)

## Usage

Create a new directory for your assistant workspace:

```shell
mkdir my-assistant
cd my-assistant
```

Instantiate the template using Copier:

```shell
uv tool run --with jinja2_shell_extension copier@latest copy --trust --vcs-ref=HEAD https://github.com/iloveitaly/assistant-template .
```

Or using the GitHub shorthand:

```shell
uv tool run --with jinja2_shell_extension copier@latest copy --trust --vcs-ref=HEAD gh:iloveitaly/assistant-template .
```

## What is Provided?

Here are the key tools and features provided:

1. **`AGENTS.md`**: Top-level entrypoint for AI coding agents linking directly to [`ASSISTANT.md`](./ASSISTANT.md), [`PYTHON.md`](./PYTHON.md), cross-cutting rules, and folder indexes (`rules/`, `memories/`, `guides/`, `data/`, `scripts/`).
2. **`ASSISTANT.md`**: Architectural framework and behavioral conventions for autonomous agents:
   - Behavioral governance and system constraints in `rules/`
   - Persistent facts and process state in `memories/`
   - Living operational guides and external-system playbooks in `guides/`
   - Procedures and workflows in `sops/` (including [`sops/cleanup-workspace.md`](./sops/cleanup-workspace.md) for manual workspace audits)
   - External data provenance and caches in `data/`
   - Executable helpers in `scripts/`
3. **`PYTHON.md`**: Standalone Python scripting instructions optimized for LLM/agent code generation (PEP 723 `uv` inline metadata, `cyclopts` CLI parsing, and `pydantic` validation), filtered to omit web-app-only rules and conflicting Git commit restrictions.
4. **`Justfile`**: Task runner interface:
   - `just default`: Lists available Just recipes.
   - `just setup`: Alias for `setup-mcp`.
   - `just setup-mcp`: Adds and registers MCP servers across client configurations (`opencode`, `claude code`, `antigravity`, `codex`, `cursor`) via `mcp-add`.
   - `just camofox`: Launches the headed Camofox browser REST server (`localhost:9377`).
   - `just cleanup`: Purges workspace caches and temporary files in `tmp/`.
   - `just validate`: Verifies local Markdown links, folder inventories (including delegated subfolder indexes), and naming.
   - `just test-maintenance`: Verifies cleanup boundaries, document validation, and `PYTHON.md` filter rules with temporary fixtures.
   - `just test`: Runs all offline workspace tests (defaults to `test-maintenance`).
5. **`mise.toml` & `pytest.ini`**: Automatic tool version management (`python = "latest"`, `uv = "latest"`), Camofox browser MCP environment defaults, local secret isolation via gitignored `mise.local.toml`, and `pytest` discovery scoped to `tests/`.
6. **Default rules (`rules/`)**: Shared cross-cutting and system constraints covering persistent memory/data boundaries, private data lookup limits, relative date resolution, categorized numbering, line-by-line review tables, async sub-agent turn handling ([`rules/general.md`](./rules/general.md)), in-session learning proposals and `(learn)` commits ([`rules/learning.md`](./rules/learning.md)), GUI-only browser submissions ([`rules/browser-submissions.md`](./rules/browser-submissions.md)), Buzz CLI formatting and inter-agent delegation ([`rules/buzz.md`](./rules/buzz.md)), Google Drive CloudStorage hydration and upload limits ([`rules/google-drive.md`](./rules/google-drive.md)), 1Password CLI account selection, password generation, and `mise.toml`/`mise.local.toml` secret materialization ([`rules/onepassword.md`](./rules/onepassword.md)), Slack read/write tool hygiene ([`rules/slack.md`](./rules/slack.md)), and Todoist task/attachment handling ([`rules/todoist.md`](./rules/todoist.md)).
7. **Template Automation (`.copier/`)**:
   - `.copier/generate-python-instructions.sh` & `.copier/python-instructions.sed`: Downloads upstream LLM rules into an isolated temporary folder and filters out web-app-only and conflicting Git rules when generating `PYTHON.md`.
   - `.copier/copy-template.sh`: Pulls updated core files, maintenance scripts, and test suites from reference repositories.

## Updating

To sync an existing assistant workspace with future template changes:

```shell
uv tool run --with jinja2_shell_extension copier@latest update --trust
```
