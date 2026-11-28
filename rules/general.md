# General assistant rules

- Store persistent assistant facts in this repository's `memories/` folder; never use `save_memory` to add them to user space. Store system-derived files under `data/`, as defined in [ASSISTANT.md](../ASSISTANT.md).
- When summarizing text conversations or analyzing chat threads, do not search the internet, including for contact names or details. Use only the provided context and intended internal tools.
- Resolve relative dates in transcripts and messages against the message timestamp and the current session date, and explicitly calculate the absolute date. Account for week boundaries, late-night messages, timezone offsets, and travel return dates.
- Immediately after invoking asynchronous sub-agents or background tasks, end the turn (emit no conversational text and call no further tools). Never simulate, anticipate, or predict incoming sub-agent messages. Wait for the actual reactive system notification.
