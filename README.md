# gembridge-adapters

Configuration adapters for using [gembridge-companion](https://github.com/iglm/gembridge-companion)
(workflow tools; see the companion README for the current count) and a GemBridge remote endpoint from different MCP clients.

**Why one adapters repo instead of one repo per platform?** MCP is already the
common plug. Claude Code, Cursor, VS Code, OpenCode, Gemini CLI, Kimi Code,
Windsurf and Hermes all speak MCP over stdio (local) or Streamable HTTP +
OAuth (remote), so none of them needs adapter *code* today. What differs is
only the configuration file: its location, its top-level key (`mcpServers`
vs `servers` vs `mcp.servers`), and the field names for a local command vs a
remote URL. Those snippets churn faster than the companion core, so they live
here, versioned and validated, keeping the zero-dependency core clean.
See [DECISION.md](DECISION.md) for the full repo-vs-config evaluation.

## Two ways in

1. **Local (stdio):** the client starts `gembridge-companion` on the same
   machine. Install it first from the companion repo, then copy the local
   snippet for your client.
2. **Remote (HTTPS + OAuth):** the client connects to your GemBridge endpoint.
   Replace `YOUR-GEMBRIDGE-HOST` with your own host. Never commit a real
   token, pairing code, or personal endpoint you do not want public.

## Adapters

| Client | Local stdio | Remote HTTPS | Folder |
|---|---|---|---|
| Claude Code | `.mcp.json` | `.mcp.json` (type http) | `adapters/claude-code/` |
| Cursor | `.cursor/mcp.json` | same file, `url` | `adapters/cursor/` |
| VS Code / Copilot | `.vscode/mcp.json` (`servers`) | same file, type http | `adapters/vscode/` |
| OpenCode | `opencode.json` (`mcp.servers`) | same file, type remote | `adapters/opencode/` |
| Gemini CLI | `.gemini/settings.json` | same file, `httpUrl` | `adapters/gemini-cli/` |
| Kimi Code | `mcp.json` [verify in your version] | same file, `url` | `adapters/kimi-code/` |
| Windsurf / Devin | `mcp_config.json` | same file, `serverUrl` | `adapters/windsurf/` |
| Hermes Agent | `config.yaml` snippet | same snippet, url | `adapters/hermes/` |
| Claude web | — | custom connector by URL | `adapters/claude-web/` |
| Gemini web | — | custom connector by URL | `adapters/gemini-web/` |
| ChatGPT | — | custom MCP app [verify plan] | `adapters/chatgpt/` |

## First test, always

Whatever the client: list the tools first, then make one harmless read call
(for example `workflow_mission_templates` or `workflow_mission_list`).
Through a GemBridge hub the companion tools appear prefixed, e.g.
`workflow__workflow_mission_list`. A saved config is not proof; a returned
tool result is. See `prompts/first-test.md`.

## Rules that travel with every adapter

- The producer never approves its own work; a different verifier completes.
- Figures and doses only with a source, or marked `[por verificar]`.
- Nothing is published without the owner's word.
- No secrets, personal cases, or client data in the workspace or in configs.

## Validate

```bash
python3 tools/validate_adapters.py
python3 -m unittest discover -s tests
```

The validator parses every JSON snippet, rejects secret-looking values and
real-looking personal endpoints, and checks the documented tool list has
the companion tools covered by these adapters. Zero dependencies.

Spanish guide: [README.es.md](README.es.md). MIT license.

## Start here

1. Read the companion README first: https://github.com/iglm/gembridge-companion
2. Pick your client under `adapters/`, copy its configuration, and replace only the endpoint placeholder with your own GemBridge URL.
3. List the tools from the client, then make one harmless read call before any mission.

Configuration only: this repository contains no secrets, tokens, or personal endpoints. Never commit a real pairing code or credential here.

## Maintenance status (2026-12-10)

- Eleven client adapters are documented; client UI and plan limits change often, so each adapter keeps its verify-in-your-version note.
- Validate after every edit: `python3 tools/validate_adapters.py` and `python3 -m unittest discover -s tests`.
- Companion tool counts live in the companion README, not duplicated here, to avoid stale numbers.
