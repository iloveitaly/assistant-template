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

1. **`AGENTS.md`**: Top-level entrypoint for AI coding agents linking directly to [`ASSISTANT.md`](./ASSISTANT.md), [`PYTHON.md`](./PYTHON.md), and folder indexes (`rules/`, `memories/`, `data/`, `scripts/`).
2. **`ASSISTANT.md`**: Architectural framework and behavioral conventions for autonomous agents:
   - Behavioral governance and system constraints in `rules/`
   - Persistent facts and process state in `memories/`
   - Procedures and workflows in `sops/`
   - External data provenance and caches in `data/`
   - Executable helpers in `scripts/`
3. **`PYTHON.md`**: Standalone Python scripting instructions optimized for LLM/agent code generation (PEP 723 `uv` inline metadata, `cyclopts` CLI parsing, and `pydantic` validation), filtered to omit web-app-only rules and conflicting Git commit restrictions.
4. **`Justfile`**: Task runner interface:
   - `just default`: Lists available Just recipes.
   - `just setup`: Configures MCP servers via `setup-mcp`.
   - `just setup-mcp`: Adds and registers MCP servers across client configurations (`opencode`, `claude code`, `antigravity`, `codex`, `cursor`) via `mcp-add`.
   - `just cleanup`: Purges workspace caches and temporary files in `tmp/`.
   - `just validate`: Verifies local Markdown links, folder inventories, and cron prompt paths.
   - `just test-maintenance`: Verifies cleanup boundaries, document validation, and `PYTHON.md` filter rules with temporary fixtures.
5. **`cron.yml` & `cron.example.yml`**: Scheduled job definitions (recurrence, optional `every`, command or Markdown prompt references, and optional timeouts).
6. **`mise.toml` & `pytest.ini`**: Automatic tool version management (`python = "latest"`, `uv = "latest"`), Camofox browser MCP environment defaults, and `pytest` discovery scoped to `tests/`.
7. **Default rules (`rules/browser-submissions.md`)**: Shared behavioral constraint requiring GUI-only document attachment and external form submissions when using browser MCPs.
8. **Template Automation (`.copier/`)**:
   - `.copier/generate-python-instructions.sh` & `.copier/python-instructions.sed`: Downloads upstream LLM rules into an isolated temporary folder and filters out web-app-only and conflicting Git rules when generating `PYTHON.md`.
   - `.copier/copy-template.sh`: Pulls updated core files, maintenance scripts, and test suites from reference repositories.

## Updating

To sync an existing assistant workspace with future template changes:

```shell
uv tool run --with jinja2_shell_extension copier@latest update --trust
```
