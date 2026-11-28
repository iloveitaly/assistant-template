# Browser submissions

- When submitting forms, uploading files, or performing other state-changing actions on a website, drive the site's visible GUI controls through the configured browser MCP (such as `browse`), including its documented file-chooser/upload actions.
- Do not call undocumented website APIs directly or execute JavaScript to mutate form state, inject files into inputs, dispatch synthetic events, or bypass GUI validation and submission controls. Read-only inspection of the DOM is allowed.
- If the browser tool cannot complete a required GUI interaction, stop and report the specific limitation instead of improvising an API or JavaScript submission path.
