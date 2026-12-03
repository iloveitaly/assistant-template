# Change this once to switch MCP add launchers.
MCP_ADD := "node /Users/mike/Projects/javascript/mcp-add"

# Change this once to update the list of clients for all MCP servers.
CLIENTS := "opencode,claude code,antigravity,codex,cursor"

# list the available commands without changing workspace state
default:
    @just --list

# setup prerequisites: mise, node, uv, pnpx, browse, and the local mcp-add checkout above
# stdio MCPs also require their referenced local checkouts, apps, browser services, or paired browser extension
# HTTP connector authentication is completed in each selected client; setup registers MCPs without starting desktop apps
alias setup := setup-mcp

# configure the repository's MCP clients
setup-mcp:
	{{MCP_ADD}} --name todoist --type stdio --command "mise x -- todoist-mcp" --env "TODOIST_API_KEY=${TODOIST_API_KEY:?Set TODOIST_API_KEY before running setup}" --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name beeper --type http --url http://localhost:23373/v0/mcp --headers "Authorization=Bearer ${BEEPER_MCP_KEY}" --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name imcp --type stdio --command /Applications/iMCP.app/Contents/MacOS/imcp-server --env "IMCP_CLIENT_CREDENTIAL=${IMCP_CLIENT_CREDENTIAL:?Set IMCP_CLIENT_CREDENTIAL before running setup}" --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name superhuman-mail --type http --url https://mcp.mail.superhuman.com/mcp --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name browse --type stdio --command "browse mcp" --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name camofox-browser --type stdio --command "pnpx @askjo/camofox-browser-mcp" --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name amazon-shopping --type stdio --command "uv --directory /Users/mike/Projects/mcp/amazon-shopping-mcp run --extra camoufox amazon-mcp" --env "AMAZON_BROWSER_BACKEND=camoufox" --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name costco --type stdio --command "uv --directory /Users/mike/Projects/ai/costco-mcp run costco-mcp-server" --scope project --clients "{{CLIENTS}}"

# remove local caches and temporary files
cleanup:
    ./scripts/cleanup_assistant_workspace.py

# verify local Markdown links, folder inventories, and naming
validate:
    ./scripts/validate_assistant_folder_links.py

# verify cleanup boundaries and document validation with temporary fixtures
test-maintenance:
    ./tests/test_assistant_maintenance.py
