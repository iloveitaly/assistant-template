# Browser submissions

- Prefer `browse` by default for browser automation. Only use `camofox-browser` if a site blocks `browse` due to bot detection.
- When submitting forms, uploading files, or performing other state-changing actions on a website, drive the site's visible GUI controls through the configured browser MCP (`browse`, or `camofox-browser` when `browse` is blocked by bot detection), including its documented file-chooser/upload actions.
- Do not call undocumented website APIs directly or execute JavaScript to mutate form state, inject files into inputs, dispatch synthetic events, or bypass GUI validation and submission controls. Read-only inspection of the DOM is allowed.
- Never call a blocking browser `handoff()` silently; warn or ask the user in chat first (or complete sign-in without blocking).
- Never pass plaintext credentials (such as from 1Password) through tool arguments, tool outputs, or workspace files. When signing in with `browse`, stage secrets transiently in a `0700` private subdirectory under `browse`'s `files.dir` (not directly in shared `/tmp`), read via `files.read()`, and delete immediately after login.
- Open multi-turn `browse` tabs with `keepOpen: true` and named tab IDs so idle cleanup does not drop in-progress sessions, and close all agent-opened tabs when done.
- If the browser tool cannot complete a required GUI interaction, stop and report the specific limitation instead of improvising an API or JavaScript submission path.
