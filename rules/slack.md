# Slack rules

Rules for reading from and posting to Slack across MCP servers and `slack-cli`.

- **Split reads and writes by tool**:
  - **Reads (`channels`, `read`, `search`)**: `slack-cli` is an authorized read-only CLI for Slack when no Slack MCP is connected in the active runtime or when deterministic JSON output is preferred. A connected Slack MCP may also be used for reads.
  - **Writes (sending messages, reactions, marking read)**: Always use the workspace's configured Slack MCP (launched via [launch_slack_mcp.py](../scripts/slack/launch_slack_mcp.py) when using `@jtalk22/slack-mcp`). `slack-cli` is read-only. If the Slack MCP is missing or failing during a write task, stop and report the failure per [ASSISTANT.md](../ASSISTANT.md); do not fall back to direct API calls or browser posting without explicit authorization.
- **Launch local Slack MCP through the wrapper**:
  - Start `@jtalk22/slack-mcp` only via [launch_slack_mcp.py](../scripts/slack/launch_slack_mcp.py) with explicit `--team-id` and `--user-id` (and `--profile` when distinguishing multiple workspaces).
  - The launcher validates the `slack-cli` Keychain token (`xoxc-`) and cookie (`xoxd-`) against `slack.com/api/auth.test`, passes them only in the child environment, strips `SLACK_MCP_CHROME_PROFILE` so it never falls back to Chrome-extracted tokens, and restricts advertised MCP tools to write-only operations (`--tools=slack_send_message,slack_add_reaction,slack_remove_reaction,slack_conversations_mark`).
- **Explicit workspace targeting with `slack-cli`**:
  - Always pass `-w <workspace>` and `--json` for structured output.
  - Convert Slack permalink message IDs (`.../archives/<CHANNEL>/p<10digits><6digits>`) to `<10digits>.<6digits>` when passing `-t` to `slack-cli read`.
  - If `slack-cli` fails due to expired credentials or missing macOS Keychain access (for example, `SecItemCopyMatching failed with OSStatus -50` inside a restricted terminal sandbox), stop and report rather than falling back to browsers or ad-hoc API scripts.
- **Credential hygiene and refresh**:
  - Never write Slack tokens or cookies into MCP configuration files or command arguments.
  - Refresh expired credentials with `slack-cli auth refresh`, then restart any running MCP process to pick up the new Keychain bundle; never invoke the MCP's Chrome token-refresh tool (`slack_refresh_tokens`).
