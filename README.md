<p align="center"><img src="assets/readme-hero.svg" alt="gembridge-adapters — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml/badge.svg)](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/gembridge-adapters) [![Last commit](https://img.shields.io/github/last-commit/iglm/gembridge-adapters?style=flat-square&color=f59e0b)](https://github.com/iglm/gembridge-adapters/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Español</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Perfil de Lucas Mateo Tabares Franco</a></p>

# gembridge-adapters

Adaptadores de configuración para usar gembridge-companion y un endpoint remoto GemBridge desde distintos clientes MCP, sin duplicar código: lo que cambia entre clientes es el archivo, su clave principal y los nombres de campo.

## Arquitectura en una mirada

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 Configuración validada"]
  B["🖱️ Cursor / VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode / Hermes"] --> E
  E --> F["🧩 Companion local"]
  E --> G["🌐 Endpoint remoto OAuth"]
```

## Qué incluye

| Vía | Cuándo |
|---|---|
| Local `stdio` | El cliente arranca el companion en la misma máquina |
| Remota HTTPS + OAuth | El cliente conecta a tu endpoint GemBridge |
| Validación | Snippets versionados y probados, sin tokens reales |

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
