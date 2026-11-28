# Change this once to switch MCP add launchers.
MCP_ADD := "node /Users/mike/Projects/javascript/mcp-add"

# Change this once to update the list of clients for all MCP servers.
CLIENTS := "opencode,claude code,antigravity,codex,cursor"

# list the available commands without changing workspace state
default:
    @just --list

# configure the repository's MCP clients
# setup prerequisites: node, uv, pnpx, and the local mcp-add checkout above
# stdio MCPs also require their referenced local checkouts, apps, or browser services
# HTTP connector authentication is completed in each selected client; setup registers MCPs without starting desktop apps
setup: setup-mcp

setup-mcp:
	{{MCP_ADD}} --name todoist --type http --url https://ai.todoist.net/mcp --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name beeper --type http --url http://localhost:23373/v0/mcp --headers "Authorization=Bearer ${BEEPER_MCP_KEY}" --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name imcp --type stdio --command /Applications/iMCP.app/Contents/MacOS/imcp-server --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name superhuman-mail --type http --url https://mcp.mail.superhuman.com/mcp --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name amazon-shopping --type stdio --command "uv --directory /Users/mike/Projects/mcp/amazon-shopping-mcp run --extra camoufox amazon-mcp" --env "AMAZON_BROWSER_BACKEND=camoufox" --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name browsermcp --type stdio --command "pnpx @browsermcp/mcp@latest" --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name slack --type stdio --command "pnpx @jtalk22/slack-mcp" --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name chrome-devtools --type stdio --command "pnpx chrome-devtools-mcp" --scope project --clients "opencode,claude code,antigravity,codex"
	{{MCP_ADD}} --name facebook-marketplace --type stdio --command "node /Users/mike/Projects/ai/personal-assistant/mcps/facebook-marketplace-mcp/dist/index.js" --env "CHROME_PROFILE=Profile 12" --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name camofox-browser --type stdio --command "pnpx @askjo/camofox-browser-mcp" --scope project --clients "{{CLIENTS}}"
	{{MCP_ADD}} --name costco --type stdio --command "uv --directory /Users/mike/Projects/ai/costco-mcp run costco-mcp-server" --scope project --clients "{{CLIENTS}}"

# remove local caches and temporary files
cleanup:
    ./scripts/cleanup_assistant_workspace.py

# verify local Markdown links, folder inventories, and configured prompt paths
validate:
    ./scripts/validate_assistant_folder_links.py

# verify cleanup boundaries and document validation with temporary fixtures
test-maintenance:
    ./tests/test_assistant_maintenance.py
