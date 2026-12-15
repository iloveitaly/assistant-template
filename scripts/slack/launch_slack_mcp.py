#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = ["cyclopts", "httpx", "pydantic"]
# ///
"Launch the Slack MCP with a validated workspace credential from slack-cli's Keychain"

import json
import os
import subprocess

from cyclopts import App
import httpx
from pydantic import BaseModel, ConfigDict, SecretStr

app = App()

# pinned MCP server package launched over stdio
SLACK_MCP_PACKAGE = "@jtalk22/slack-mcp@5.2.1"

# advertise only workspace write tools; read-only queries use slack-cli
WRITE_ONLY_MCP_TOOLS = (
    "slack_send_message",
    "slack_add_reaction",
    "slack_remove_reaction",
    "slack_conversations_mark",
)


class WorkspaceCredential(BaseModel):
    model_config = ConfigDict(hide_input_in_errors=True)
    id: str
    token: SecretStr


class CliCredentials(BaseModel):
    model_config = ConfigDict(hide_input_in_errors=True)
    workspaces: list[WorkspaceCredential]
    cookie: SecretStr


def read_credentials() -> CliCredentials:
    "Read the CLI's existing credential bundle without printing or copying secrets"

    result = subprocess.run(
        ["/usr/bin/security", "find-generic-password", "-s", "slack-cli", "-a", "credentials", "-w"],
        capture_output=True, text=True, check=True, timeout=15,
    )
    return CliCredentials.model_validate_json(result.stdout)


def validate_identity(identity: dict, team_id: str, user_id: str) -> None:
    "Require the configured workspace and sender before starting an MCP process"

    assert identity.get("ok"), "Slack auth failed; refresh slack-cli credentials and restart the MCP"
    assert identity.get("team_id") == team_id, "Slack credentials belong to a different workspace"
    assert identity.get("user_id") == user_id, "Slack credentials belong to a different sending account"


def credential_environment(
    credentials: CliCredentials,
    team_id: str,
    user_id: str,
    profile: str | None = None,
) -> tuple[dict[str, str], dict]:
    "Select a token by team ID and bind the server to the validated CLI session"

    matches = [workspace for workspace in credentials.workspaces if workspace.id == team_id]
    assert len(matches) == 1, "Expected exactly one workspace credential in slack-cli"
    token = matches[0].token.get_secret_value()
    cookie = credentials.cookie.get_secret_value()
    assert token.startswith("xoxc-") and cookie.startswith("xoxd-"), "Unexpected Slack credential format"
    response = httpx.post(
        "https://slack.com/api/auth.test",
        headers={"Authorization": f"Bearer {token}", "Cookie": f"d={cookie}"},
        data={}, timeout=15,
    )
    response.raise_for_status()
    identity = response.json()
    validate_identity(identity, team_id, user_id)
    environment = dict(os.environ)
    # environment credentials take precedence over stored or Chrome-extracted tokens on every API call
    environment.update(SLACK_TOKEN=token, SLACK_COOKIE=cookie)
    resolved_profile = profile or environment.get("SLACK_MCP_PROFILE")
    if resolved_profile:
        environment["SLACK_MCP_PROFILE"] = resolved_profile
    environment.pop("SLACK_MCP_CHROME_PROFILE", None)
    return environment, identity


@app.default
def main(*, team_id: str, user_id: str, profile: str | None = None, check: bool = False) -> None:
    "Validate CLI credentials, then replace this launcher with the stdio MCP server"

    environment, identity = credential_environment(read_credentials(), team_id, user_id, profile=profile)
    if check:
        print(json.dumps({key: identity[key] for key in ("team", "team_id", "user", "user_id")}))
        return
    # keep credentials out of argv/config files and preserve the MCP stdio transport
    os.execvpe(
        "pnpx",
        ["pnpx", SLACK_MCP_PACKAGE, f"--tools={','.join(WRITE_ONLY_MCP_TOOLS)}"],
        environment,
    )


if __name__ == "__main__":
    app()
