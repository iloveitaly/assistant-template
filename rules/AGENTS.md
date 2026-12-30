# Rules folder

Rules govern assistant behavior during both explicitly provided SOPs and ad-hoc requests. Follow [ASSISTANT.md](../ASSISTANT.md) for the distinction between rules, factual memories, operational guides, workflows, and system data.

## Authoring

- Use one file per system or cross-cutting concern, with a lowercase, hyphenated filename.
- Write short, enforceable constraints for ownership, permissions, formatting, tool parameters, and update semantics.
- Keep facts, recorded preferences, entity or account identifiers, and process state in [memories](../memories/AGENTS.md), and external-system playbooks or mutable reference tables in [guides](../guides/AGENTS.md). Link to their authoritative location when a rule depends on them.
- Keep ordered workflow steps in an explicitly invoked SOP. Rules must apply on their own and must not depend on or list SOPs.
- Update this inventory and repair affected references when adding, moving, or removing a rule file. The root `AGENTS.md` links cross-cutting rules and this index rather than individual system rules.

## Files

| File | Scope |
|---|---|
| [general.md](general.md) | Persistent context storage boundaries, private data lookup limits, relative date resolution, categorized numbering, line-by-line review tables, and async turn termination |
| [learning.md](learning.md) | In-session learning triggers, anti-noise exclusions, single-home routing, and apply-and-commit rules |
| [browser-submissions.md](browser-submissions.md) | Default to `browse` (`camofox-browser` only on bot detection); GUI-only form/upload actions, non-blocking CLI handoffs, UTF-8 secret staging, and tab hygiene |
| [buzz.md](buzz.md) | Buzz CLI GFM formatting constraints, channel/thread reading, agent `@mention` paging, and post-restart retry rules |
| [google-drive.md](google-drive.md) | macOS DriveFS `dataless` file hydration, `gwscli` base64 upload limits, and browser upload staging |
| [onepassword.md](onepassword.md) | Explicit `--account` selection, auto-generated passwords via `op`, save-before-submit account creation, default vault selection, and `mise.toml`/`mise.local.toml` secret materialization |
| [slack.md](slack.md) | Read/write split between `slack-cli` and write-only Slack MCP wrapper, workspace targeting, and credential hygiene |
| [todoist.md](todoist.md) | Explicit-only task creation, bullet comments, Beeper deep links, and MCP attachment inspection/image decoding |
