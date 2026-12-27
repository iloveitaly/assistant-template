# Buzz CLI and message formatting rules

Constraints for sending and formatting messages via the `buzz` CLI (`buzz messages send --channel <channel_uuid> --content -`, using UUIDs from `buzz channels list`).

## Message formatting

- Use standard GitHub Flavored Markdown (GFM): headings, **bold**, *italic*, ***bold italic***, ~~strikethrough~~, inline `` `code` `` pills, GFM tables (with column alignment and inline code), line-leading `>` blockquotes, `---` horizontal rules, task checkboxes (`- [x]` / `- [ ]`), lists, and links.
- Use Markdown headings (`##`) for category headers when posting structured digests or briefings to Buzz so sections render with clear visual hierarchy.
- Never use raw HTML tags (`<span>`, `<font>`, `<mark>`), LaTeX/KaTeX expressions, or ANSI escape sequences—Buzz Desktop renders them as literal text and does not support custom text colors.
- Do not rely on fenced code block language tags (`diff`, `json`, etc.) for colorized syntax highlighting—Buzz renders fenced code blocks as plain monochrome monospace cards.
- Use GFM tables, inline `` `code` `` pills, `>` blockquotes, `---` dividers, and emoji indicators when structured layout or visual emphasis is needed.

## Reading messages and inter-agent delegation

- Read channel history with `buzz messages get --channel <channel_uuid> --limit <N>` and inspect threads with `buzz messages thread --channel <channel_uuid> --event <event_id>` (there is no `buzz messages list` subcommand, and `--event` is a required flag, not a positional argument).
- When paging another Buzz agent (store known channel UUIDs and agent pubkeys in [memories](../memories/AGENTS.md)), pass `--mention <pubkey>` alongside the `@Name` text in `--content` so the agent is reliably notified.
- When retrying a delegated request after a target agent's MCPs start up or restart, send a fresh top-level message in the channel rather than replying inside a failed thread so the agent starts a clean session with freshly loaded MCPs.
