# Rules folder

Rules govern assistant behavior during both explicitly provided SOPs and ad-hoc requests. Follow [ASSISTANT.md](../ASSISTANT.md) for the distinction between rules, factual memories, workflows, and system data.

## Authoring

- Use one file per system or cross-cutting concern, with a lowercase, hyphenated filename.
- Write short, enforceable constraints for ownership, permissions, formatting, tool parameters, and update semantics.
- Keep facts, recorded preferences, entity or account identifiers, and process state in [memories](../memories/AGENTS.md). Link to their authoritative location when a rule depends on them.
- Keep ordered workflow steps in an explicitly invoked SOP. Rules must apply on their own and must not depend on or list SOPs.
- Update this inventory and repair affected references when adding, moving, or removing a rule file. The root `AGENTS.md` links cross-cutting rules and this index rather than individual system rules.

## Files

| File | Scope |
|---|---|
| [general.md](general.md) | Persistent context storage boundaries, private data lookup limits, relative date resolution, and async turn termination |
| [reflection.md](reflection.md) | End-of-task triggers, routing rules, and approval guardrails for proposing workspace or template improvements |
| [browser-submissions.md](browser-submissions.md) | Default to `browse` (use `camofox-browser` only when blocked by bot detection); GUI-only form actions, uploads, and external submissions with no manual API or JavaScript submission paths |
| [onepassword.md](onepassword.md) | Auto-generated passwords via `op`, save-before-submit account creation, and default vault selection |
