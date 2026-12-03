# General assistant rules

- Store persistent assistant facts in this repository's `memories/` folder; never write them to global user-level client memory (such as `save_memory`). Store system-derived files under `data/`, as defined in [ASSISTANT.md](../ASSISTANT.md).
- When summarizing messages, threads, or private records, do not search the public web for participant names or personal details; rely on the provided context and configured workspace tools unless asked otherwise.
- Resolve relative dates (such as "tomorrow", "next Friday", or "last week") against the source item's timestamp rather than only the current session date, and state the resolved calendar date explicitly. Account for week boundaries, late-night timestamps, and timezone offsets.
- Immediately after invoking asynchronous sub-agents or background tasks, end the turn: call no further tools, and emit no conversational text unless the runtime rejects empty assistant output (in which case emit at most a single factual one-line wait status). Never poll, simulate, anticipate, or predict incoming sub-agent or task messages; wait for the reactive system notification.
