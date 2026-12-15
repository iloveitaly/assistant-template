# Cleanup workspace

## Objective

Audit `rules/`, `memories/`, `guides/`, `sops/`, and `scripts/` for fragmentation, cross-folder duplication, narrative drift, and stale entries; present a numbered consolidation and pruning proposal; and apply and commit only user-approved changes with verified links and indexes.

## Scope

Covers Markdown documents, helper scripts, and `AGENTS.md` folder inventories in the current workspace (plus workspace-local `.agents/skills/` when present). Does not modify `data/` payloads, generated client configs, or external/global skill directories; use `just cleanup` for filesystem cache and `tmp/` removal.

## Inputs

- Folder inventories (`AGENTS.md`, `rules/AGENTS.md`, `memories/AGENTS.md`, `guides/AGENTS.md`, `data/AGENTS.md`, `scripts/AGENTS.md`) and all files in `rules/`, `memories/`, `guides/`, `sops/`, and `scripts/`.
- Optional focus area from the user (for example, a specific system or folder).

## Actions and outputs

1. Produce a structured dry-run cleanup report grouped into **Consolidations**, **Reclassifications**, **In-place Distillations**, and **Stale/Obsolete Candidates**, then stop and wait for user selection.
2. After explicit user approval, apply selected edits, update all affected relative links and `AGENTS.md` indexes, run `just validate`, and commit isolated changes with `docs(learn): <summary>` (`## Learning` / `## Improvements`).

## Completion

- If the user declines all proposals or requests report-only mode, no workspace files are modified.
- For approved items, all merged/reclassified content lives in a single authoritative file, removed files have no remaining inbound links, `AGENTS.md` inventories match files on disk, `just validate` exits `0`, and approved changes are committed.
- Conclude with `JOB_STATUS: SUCCESS` (or `JOB_STATUS: FAILED: <reason>` if validation or file updates cannot be completed cleanly).

## Partial failure

If an approved merge or move would break an unresolved reference or conflict with uncommitted edits the user wants preserved, leave that cluster untouched, report the conflict, complete independent approved items, and re-run `just validate`.

## Procedure

### Phase 1: Audit and dry-run proposal (read-only)

1. Read all folder `AGENTS.md` indexes and every file under `rules/`, `memories/`, `guides/`, and `sops/`, plus docstrings/headers in `scripts/` (and local `.agents/skills/` if present).
2. Identify candidates across five checks:
   - **Concern fragmentation**: Multiple narrow files sharing a system or domain prefix that belong as labeled sections inside one `<system>.md` or `<concern>.md` file.
   - **Misrouted or duplicated knowledge**: Facts/preferences duplicated across `memories/`, `guides/`, and `rules/`; imperative directives stored in `memories/` or `guides/`; declarative facts or mutable reference tables stored in `rules/`; operational playbooks cluttering the repo root; or system-wide pitfalls trapped only inside `sops/` where ad-hoc tasks never load them.
   - **Rule and memory rot**: Appended `"Update:"` notes, session/incident narratives, ticket/PR numbers in rules, blanket `"X tool does not work"` claims, or files exceeding ~200 lines that mix workflows with constraints.
   - **Stale or undated memories**: Mutable facts lacking observation dates, expired transient notes, or contradicted entries.
   - **Script extraction**: Repeated multi-line shell or parsing logic duplicated across SOPs or rules that belongs in `scripts/`.
3. Present a concise numbered proposal and **pause for explicit user approval**. Make zero edits in Phase 1.

### Phase 2: Apply approved changes, verify, and commit

1. Capture current `git status` and diffs, and re-read each approved source and destination file before editing.
2. Distill merged rules to `imperative constraint + one-clause why`; preserve original observation dates on surviving memory facts and guide references; rewrite any relative links in `AGENTS.md`, `rules/`, `memories/`, `guides/`, `sops/`, and `data/` that pointed to consolidated or removed files.
3. Update `rules/AGENTS.md`, `memories/AGENTS.md`, `guides/AGENTS.md`, and `scripts/AGENTS.md` scopes and file tables.
4. Run `just validate`, stage only the cleanup changes, commit with `docs(learn): <summary>` (`## Learning` and `## Improvements`), and emit `JOB_STATUS: SUCCESS`.
