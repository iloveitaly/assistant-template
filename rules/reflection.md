# Post-task reflection and instruction improvements

Apply at the end of a multi-step task across all systems. Stay silent when none of the triggers below occurred.

## Triggers

Append a short *"Worth codifying?"* note after delivering the task result **only** when at least one of these happened in the session:

- **User course-correction**: The user corrected a wrong assumption, tool/CLI choice, skill match, or workflow boundary.
- **Undocumented system or API gotcha**: Completing the work uncovered a non-obvious API behavior, authentication constraint, rate/pagination limit, or environment requirement that took multiple attempts to diagnose.
- **Repeated ad-hoc scripting**: Two or more one-off commands or temporary scripts were written for the same mechanical operation in one conversation.
- **Template or shared-skill gap**: Completing the task exposed a generalizable workflow, validation, or tooling improvement that belongs upstream in the workspace template or a shared skill rather than only in this repository.

## Routing and guardrails

- Map each proposed change to its single authoritative home per [ASSISTANT.md](../ASSISTANT.md):
  - Standing behavioral constraint or system gotcha: `rules/<concern>.md` (indexed in [rules/AGENTS.md](AGENTS.md))
  - Dated factual context, recorded preference, or process state: `memories/<concern>.md` (indexed in [memories/AGENTS.md](../memories/AGENTS.md))
  - Reusable deterministic helper: `scripts/<system>/<operation>.py` (indexed in [scripts/AGENTS.md](../scripts/AGENTS.md))
  - Ordered repeatable workflow: `sops/<workflow>.md`
  - Template or shared-skill fix: upstream repository change
- Cite the specific correction, error, or repeated script from the conversation; never propose generic best practices.
- Check existing `rules/`, `memories/`, and `scripts/` indexes before proposing so duplicates are avoided, and flag stale entries when new facts supersede them.
- Keep the inline proposal to 1-3 lines naming the target file(s) and what would be recorded.
- Never write or modify `rules/`, `sops/`, `AGENTS.md`, or upstream repositories without explicit user approval.
