# Assistant folder instructions

## Find the relevant instructions before acting

1. Read the rules for each system or concern you will work with. An index description tells you what a file covers; read the linked file for the actual constraints.
2. Follow only the SOPs explicitly provided by the user. Do not search for, select, or open additional SOPs, including those referenced by another file. When no SOP is provided, work from the user's request and the relevant rules and context.
3. Use `memories/AGENTS.md` to locate relevant context and process state. Read the relevant entries and check dates and sources before relying on information that may have changed.
4. When working with an external system, program, schema, contact directory, or pricing model, consult `guides/AGENTS.md` for maintained operational guides and check dates and sources on mutable details.
5. Before using stored data, consult `data/AGENTS.md` for the available files, their formats, source authority, and provenance. Before editing files, read any applicable directory instructions. Do not create missing folders or indexes just to read them.

## System checks

- Confirm that the MCPs required for the task are connected and usable before beginning work that depends on them.
- If a required MCP server or tool is missing or disconnected at startup, wait about a minute and recheck once before failing—MCP servers can take a minute or so to come online.
- If a required MCP is still missing, disconnected, timing out, or failing, stop the dependent work early. Immediately tell the user which system failed and what you were trying to do, and conclude with `JOB_STATUS: FAILED: <reason>`.
- Retry the intended tool once if a failure looks transient. If it still fails, report and wait.
- Do not search for or attempt workarounds through alternate APIs, local scripts, browsers, or substitute data sources unless the user explicitly asks for one.

## Know where information belongs

Use the paths identified by the root `AGENTS.md`. Paths below are relative to the current project folder:

```text
AGENTS.md            # entry point to this guide, general rules, and folder indexes
rules/               # behavioral and system constraints
  AGENTS.md          # instructions for maintaining rule files
memories/            # factual context and process state
  AGENTS.md          # index of available memories and state files
guides/              # living operational guides and external-system playbooks
  AGENTS.md          # index of available operational guides
sops/                # procedures explicitly invoked by the user
data/                # non-Markdown files derived from external systems
  AGENTS.md          # index of system data files and reading guidance
  <system>/          # one subfolder per source system
scripts/             # system subfolders and general-purpose helpers
  AGENTS.md          # index of available scripts
  <system>/          # helpers scoped to a source system
  validate_assistant_folder_links.py
Justfile             # setup, cleanup, and validation commands
tmp/                 # local temporary runtime files
```

Use `sops/` for procedures in this repository. Store system data under `data/`, with one subfolder per source system. Create a directory only when it has a file to hold; a system does not need every component shown above.

## Maintain links in `AGENTS.md`

Keep the root `AGENTS.md` concise: link to `ASSISTANT.md`, the general rules, and the folder indexes. Maintain system-rule links in `rules/AGENTS.md` and each other folder's inventory in its own index. SOPs are supplied with the task and do not need an index for automatic discovery.

When authoring SOPs or other workspace documents, omit references to `ASSISTANT.md` and other files already referenced by the applicable `AGENTS.md` files. The agent has already loaded those instructions and references. Include only additional references needed for the task.

Describe each linked file's scope. For example, use “Calendar: event ownership and scheduling defaults” as the index description, and maintain the actual permissions and defaults in the rule file.

Keep an `AGENTS.md` index in each of `rules/`, `memories/`, `guides/`, `data/`, and `scripts/`. List the files and system subfolders that exist, with relative links and short descriptions of their purpose; a system subfolder may delegate its per-file inventory to its own `AGENTS.md` linked from the parent index. Update the appropriate index when adding, moving, or removing a file, and repair affected links. Keep detailed information in one authoritative place.

## Use rules to govern your behavior

Apply the relevant rules during both documented procedures and ad-hoc requests. Rules cover constraints such as ownership, permissions, formatting, update semantics, verified tool quirks, and required tool parameters. Because SOPs load only when explicitly provided by the user, any system constraint, pitfall, or preference that must also apply during ad-hoc work belongs in `rules/<system>.md`, not solely inside an SOP.

When maintaining rules, use one file per system or concern and follow `rules/AGENTS.md`. Write short, enforceable instructions stating the constraint and brief mechanism ("why") without session narrative, dates, or ticket numbers. Edit inaccurate or superseded rules in place rather than appending update notes. Keep ordered workflow steps in an SOP and factual context in memories.

Classify information by its purpose. An account identifier or renewal date is a fact even though it stays the same. A recorded preference is factual context; an instruction governing how you act on that preference is a rule. Record each item in one authoritative location rather than duplicating it across `memories/`, `guides/`, and `rules/`. When a rule depends on a stored fact or operational reference, link to its authoritative location.

Link from SOPs to additional rules not already referenced by the applicable `AGENTS.md` files. Keep rules applicable on their own, without dependencies on or indexes of particular SOPs.

## Use memories for facts and process state

Use `memories/AGENTS.md` to find factual context and the current state of ongoing work. The indexed files can contain stable facts, recorded preferences, domain entities, changing circumstances, and checkpoints or cursors. Keep the facts and state values in those files; use the index to describe what each file holds.

Write memory entries as declarative facts, never imperative instructions to yourself (for example, `Primary calendar is Work (confirmed 2026-12-04)` rather than `Always use the Work calendar`); imperative directives belong in `rules/`. Omit transient facts that go stale within a week unless they track an active process cursor.

When maintaining a memory, attach sources and dates to information that may change or need verification. State when a fact was observed or confirmed. Recheck information when its age or a known change matters to the task. Replace or mark superseded entries in place while preserving original observation dates on unchanged facts. Label uncertainty and conflicting information, and retain enough source detail to resolve it.

Treat a cursor or checkpoint as a record of completed work. When following a provided SOP, use its definition of state fields (such as `last_checked_at` or a processed record ID) and verify the required results before advancing them. Store current values in the memory and update instructions in the SOP. A reference to an owning SOP identifies the process; it does not authorize loading that SOP. Add persistent state only when the process needs it.

## Use guides for domain playbooks and references

Use `guides/AGENTS.md` for maintained, reusable operational knowledge about external systems, programs, schemas, contacts, thresholds, IVR shortcuts, and pricing comparisons (`guides/<domain>.md`).

Keep `guides/` distinct from the neighboring folders:
- Put short, always-enforced behavioral constraints and verified tool quirks in `rules/`.
- Put dated personal or account facts, recorded preferences, and workflow cursors in `memories/`.
- Put third-party source material such as books, transcripts, or product catalogs in an optional `content/` folder, and non-Markdown system exports in `data/`.
- Put ordered step-by-step procedures run only when explicitly invoked in `sops/`.

Use one lowercase, hyphenated filename per domain in `guides/`, date mutable thresholds, contacts, and policies with sources, link to `rules/` and `memories/` rather than duplicating them, and index every guide in `guides/AGENTS.md`.

## Follow and maintain SOPs

An SOP, or standard operating procedure, is a workflow explicitly invoked and provided by the user. Read the provided SOP's scope, inputs, completion criteria, and partial-failure handling before executing its steps. Apply its linked rules throughout the work. A reference to another SOP does not invoke it; follow that SOP only if the user also explicitly provides it.

When asked to create or edit an SOP, use ordinary Markdown sections:

| Section | What to record |
|---|---|
| Objective | The result the process produces |
| Rules (optional) | Additional constraints or rule links not already covered by the applicable `AGENTS.md` files |
| Scope | The work covered by the SOP once the user invokes it |
| Inputs | Required information, sources, scope, and any saved state |
| Actions and outputs | What changes, what is produced, and where the result goes |
| Completion | Observable results that establish success and how to verify them |
| Heartbeat (optional) | A URL to GET after successful completion and any required state updates |
| Partial failure | What stops, what can continue independently, and how to account for completed actions |
| Procedure | Ordered steps, grouped into phases when useful |

Define completion through results you can verify. For example, a sync or review SOP can require complete retrieval of the requested scope and delivery of the output before advancing its checkpoint. Specify which failures leave saved state unchanged and how to revisit unfinished work. For workflows that change an external system, explain how a retry avoids repeating actions already completed.

Include only applicable sections and fields. Keep operating instructions in the Markdown body. Add frontmatter only when a concrete tool consumes metadata such as a description or system name.

### Job status indicator

When executing an SOP, conclude the final response with a dedicated status line:

- `JOB_STATUS: SUCCESS` when all steps completed successfully or met completion criteria, including clean checks where no actions were needed.
- `JOB_STATUS: FAILED: <reason>` when stopping early due to a system check failure, missing or failing MCP, unrecoverable tool error, or unmet completion criteria.

Place any end-of-task learning proposals (per `rules/learning.md`) before this final `JOB_STATUS:` line.

### Heartbeat

An SOP can include an optional `Heartbeat` section containing a single URL:

```markdown
## Heartbeat

https://example.com/heartbeat
```

After verifying all completion criteria and required state updates, send an HTTP GET to that URL and check for a successful response. Omit the request when the section is absent or the workflow is incomplete. If the request fails, report the heartbeat delivery failure separately without rerunning the completed workflow.

### Commit memory changes

Before an SOP changes memory files, capture the initial Git status and staged and unstaged diffs for `memories/`, and note any preexisting untracked files. Use that baseline to identify changes produced by this workflow.

After the SOP completes and its heartbeat request finishes, commit only its added, modified, or deleted content under `memories/`. If no heartbeat is configured, commit after verifying completion and state updates. A heartbeat delivery failure does not prevent committing memory updates from the completed workflow.

Use the commit message `Update memories`. Preserve unrelated staged and unstaged changes, including those in memory files; do not stage or commit the entire directory. When a workflow edits an already modified file, isolate its changes from the baseline. If they cannot be separated safely, leave that file uncommitted and report it. Skip the commit when the workflow produced no memory changes that can be committed separately.

## Store system data in `data/`

Store non-Markdown files derived from external systems in `data/`. Use a subfolder named for each source system, such as `data/<system>/records.jsonl`. JSON, JSONL, CSVs, PDFs, and other exported or extracted files belong in the corresponding system's subfolder. The folder's `AGENTS.md` holds its index and reading guidance.

Index system subfolders and data files in `data/AGENTS.md`. Describe file formats, naming conventions, authoritative sources, and provenance alongside the relevant entries so data can be read without loading an SOP. Put ordered update steps in the owning SOP; references to that SOP identify it without invoking it. Link to the state file when applicable.

Retain source references such as record IDs, URLs, or original filenames so values can be traced back to their source system. Preserve saved original files. When extracting records from them, identify the source file and a useful location within it, such as a page or record ID.

Use structured records for routine queries. Check the original when a value is disputed, ambiguous, or needs source verification. Treat the original as authoritative for what that source says. Correct extraction errors in derived records while preserving the original and its reference. When original sources disagree, record the conflict and follow the collection's authority rules.

## Use scripts for deterministic work

Use `scripts/AGENTS.md` to locate helpers for operations such as pagination, normalization, validation, and parsing. Follow the inputs, outputs, and failure behavior documented in the script or the provided SOP.

Organize system-specific scripts in a subfolder named for that system, using the same names as `data/`. For example, helpers for a `billing` source belong in `scripts/billing/`. Place scripts that are not tied to a particular system directly under `scripts/`.

Use descriptive filenames that identify the system and specific operation, even within a system subfolder: for example, `sync_billing_invoices.py`. For workspace-wide scripts, name the scope and operation, such as `validate_assistant_folder_links.py`. Avoid generic names such as `cleanup.py`, `utils.py`, or `helpers.py`.

Add a helper when a workflow repeatedly reconstructs the same mechanical operation. Add its path and purpose to `scripts/AGENTS.md`, and document invocation details in the script. Link to it from the SOP being maintained when applicable. Keep MCP server implementations in their own repositories; record how to launch or connect to them in this folder.

## Use the Justfile for repository commands

Keep these commands in the top-level `Justfile`:

| Command | Purpose |
|---|---|
| `just` | List available repository commands |
| `just setup` | Configure MCPs and other state required by the repository |
| `just cleanup` | Remove lingering caches and temporary entries in `tmp/` |
| `just validate` | Check local Markdown links, folder inventories, and naming |
| `just test-maintenance` | Run offline regression checks for cleanup, validation, and instruction filters |
| `just test` | Run all offline workspace tests (defaults to `test-maintenance`) |

Run these commands from the project root. Keep MCP registrations and client selection in `setup`, and apply registrations through `mcp-add`. Leave generated client configuration files alone. Document required environment variables and supporting processes alongside the relevant command.

## Propose and commit session learnings

Do not silently create or modify `rules/`, `memories/`, `guides/`, `sops/`, `scripts/`, or `AGENTS.md` to record incidental learnings discovered during a task. Evaluate completed work against [rules/learning.md](rules/learning.md), propose candidate updates inline at the end of the turn, and apply them only after explicit user approval.

Two cases do not require a separate proposal step:
- The user's request explicitly asks to add, update, or reorganize a rule, memory, guide, script, or SOP.
- An explicitly provided SOP defines process state or checkpoint updates in `memories/` as part of its execution.

### Commit approved learnings

Before applying an approved learning (or a direct user request to codify a learning), inspect `git status` and diffs so unrelated staged or unstaged changes are preserved. After editing the target files, updating affected `AGENTS.md` indexes, and verifying `just validate` passes, stage and commit **only** the learning changes using a `(learn)` commit scope (`docs(learn): <summary>`, or `feat(learn): <summary>` when adding a helper script under `scripts/`) with `## Learning` and `## Improvements` sections in the commit body:

```text
docs(learn): <concise summary of workspace update>

## Learning
<What happened in the session: the user correction, verified API/tool quirk, durable fact, or repeated operation that motivated the change.>

## Improvements
- <Target file path and specific rule, memory, guide, script, SOP, or index change made.>
```

Never stage the entire repository blindly (`git add -A`). If a target file contains unrelated uncommitted changes that cannot be isolated cleanly, leave that file uncommitted and report it.

## Check your changes

After maintaining these files, verify relative links and update affected indexes. Check that rules, facts, operational references, and state values each have one authoritative home, that SOPs include needed references beyond those in the applicable `AGENTS.md` files, and that source references still resolve.
