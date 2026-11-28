# Post-task reflection and instruction improvements

Apply at the end of a multi-step task across all systems. Stay silent when none of the triggers below occurred.

## Triggers

Append a short *"Worth codifying?"* note after delivering the task result **only** when at least one of these happened in the session:

- **User course-correction**: The user corrected a wrong assumption, tool/CLI choice, skill match, or workflow boundary.
- **Undocumented system or API gotcha**: Completing the work uncovered a non-obvious API version split, auth restriction, environment requirement, or billing gate that took multiple calls to diagnose.
- **Repeated ad-hoc scripting**: Two or more one-off `scratch/` or `tmp/` scripts were written for the same system or API in one conversation.
- **Cross-repo pattern**: Work across multiple tasks or repositories exposed a recurring defect or improvement that belongs upstream in a shared template (such as `iloveitaly/assistant-template`) or shared skill.

## Routing and guardrails

- Map each proposed change to its single authoritative home per [ASSISTANT.md](../ASSISTANT.md):
  - Standing behavioral constraint or system gotcha: `rules/<concern>.md` (indexed in [rules/AGENTS.md](AGENTS.md))
  - Dated account context, preference, or external bug: `memories/<concern>.md` (indexed in [memories/AGENTS.md](../memories/AGENTS.md))
  - Reusable deterministic helper: `scripts/<system>/<operation>.py` (indexed in [scripts/AGENTS.md](../scripts/AGENTS.md))
  - Ordered repeatable workflow: `sops/<workflow>.md`
  - Template or shared-skill fix: upstream repository change
- Cite the specific correction, error, or repeated script from the conversation; never propose generic best practices.
- Check existing `rules/`, `memories/`, and `scripts/` indexes before proposing so duplicates are avoided, and flag stale entries when new facts supersede them.
- Keep the inline proposal to 1-3 lines naming the target file(s) and what would be recorded.
- Never write or modify `rules/`, `sops/`, `AGENTS.md`, or upstream repositories without explicit user approval.
