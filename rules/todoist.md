# Todoist rules

- Never create tasks unless the user explicitly asks.
- Format Todoist comments as short bullet points rather than a single long paragraph.
- When a task comes from a Beeper thread, include the chat deep link in the description: `beeper://select-thread/{network}/{chatID}` (URL-encode `chatID` if it contains `#` or other reserved characters; `network` is the lowercase Beeper network name without a `bridge-` prefix, such as `signal` or `imessage`).

## Task links and attachments

- When given a Todoist task link, read the task, comments, and attachments before proposing a plan to accomplish it.
- Use `find-comments` to obtain `fileAttachment.fileUrl`, then `view-attachment` with that URL. Do not use a browser, `curl`, or web fetch for attachment retrieval unless the user explicitly asks.
- If the MCP returns image bytes that are truncated in the chat preview, materialize the saved session payload with [decode_mcp_image.py](../scripts/todoist/decode_mcp_image.py) (`./scripts/todoist/decode_mcp_image.py /path/to/mcp-call.txt`), then inspect the printed image path. This uses the intended tool's returned bytes rather than an alternate data source.
- For a returned base64 PDF payload, decode the session payload to a local PDF and extract text with an available PDF reader such as `pdftotext -layout`.
- If attachment retrieval fails, follow [ASSISTANT.md](../ASSISTANT.md): report, retry the same tool once when transient, then stop dependent work without switching to an alternate tool or account unless explicitly asked.
