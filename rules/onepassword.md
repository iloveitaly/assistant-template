# 1Password rules

- **Explicit account flag:** Always pass `--account <url>` to `op` commands when multiple 1Password accounts are configured (discover configured accounts with `op account list`), because omitting `--account` fails or blocks on interactive account selection.
- **Auto-generate passwords:** Always let the 1Password CLI (`op`) generate passwords using `--generate-password` (for example, `op item create --generate-password` or `op item edit --generate-password`).
- **Never choose passwords manually:** Never invent, pick, or manually define passwords when registering accounts or creating 1Password entries.
- **Save before submitting:** When creating a new online account, create the 1Password item with `--generate-password` (and retrieve the generated value) before submitting the website's registration form so credentials are not lost if a later step fails.
- **Vault selection:** Store new logins in the vault specified by the user (or `Private` when no vault is specified).
- **Local env materialization:** Store 1Password-backed API keys and tokens as resolved values under `[env]` in gitignored `mise.local.toml` with a `# op://<vault>/<item>/<field>` comment (including `--account <url>` when multiple accounts are configured) directly above each env line, and record the commented `op://` reference alongside the env var name (never the resolved value) in tracked `mise.toml`, so secrets load without repeated `op` prompts and can be regenerated on rotation or if `mise.local.toml` is wiped.
