# OpenCode

Current shape puts servers under `mcp.servers`; the v1 shape put names directly under `mcp` with `enabled`. Both snippets are included and labelled — use the one your installed version reads, and verify with `opencode mcp list`. Remote servers use OAuth by default; sign in via `/mcps` if it shows needs authentication. First test: list tools, one harmless read call.
