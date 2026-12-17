<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="gembridge-adapters — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml/badge.svg)](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/gembridge-adapters) [![Last commit](https://img.shields.io/github/last-commit/iglm/gembridge-adapters?style=flat-square&color=f59e0b)](https://github.com/iglm/gembridge-adapters/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>English</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Profile of Lucas Mateo Tabares Franco</a></p>

# gembridge-adapters

Configuration adapters to use gembridge-companion and a remote GemBridge endpoint from different MCP clients, without duplicating code: what changes between clients is the file, its main key and the field names.

**Base, contribution and scope:** the base is GemBridge (work of mingzi206-gh, MIT) and its house companion; this repo's contribution is only the configuration adapters per MCP client, validated without real tokens. No adapter touches production or stores credentials: everyone puts their own endpoint and key outside the repo.

## Architecture at a glance

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 Validated configuration"]
  B["🖱️ Cursor / VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode / Hermes"] --> E
  E --> F["🧩 Local companion"]
  E --> G["🌐 Remote OAuth endpoint"]
```

## What's included

| Path | When |
|---|---|
| Local `stdio` | The client starts the companion on the same machine |
| Remote HTTPS + OAuth | The client connects to your GemBridge endpoint |
| Validation | Versioned, tested snippets, with no real tokens |

## Two ways in

1. **Local (stdio):** the client starts `gembridge-companion` on the same machine. Install it first from the companion repo, then copy the local snippet for your client.
2. **Remote (HTTPS + OAuth):** the client connects to your GemBridge endpoint. Replace `YOUR-GEMBRIDGE-HOST` with your own host. Never commit a real token, pairing code, or personal endpoint you do not want public.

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

Whatever the client: list the tools first, then make one harmless read call (for example `workflow_mission_templates` or `workflow_mission_list`). Through a GemBridge hub the companion tools appear prefixed, e.g. `workflow__workflow_mission_list`. A saved config is not proof; a returned tool result is. See `prompts/first-test.md`.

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

The validator parses every JSON snippet, rejects secret-looking values and real-looking personal endpoints, and checks the documented tool list has the companion tools covered by these adapters. Zero dependencies.

Spanish guide: [README.md](README.md). MIT license.

## Start here

1. Read the companion README first: https://github.com/iglm/gembridge-companion
2. Pick your client under `adapters/`, copy its configuration, and replace only the endpoint placeholder with your own GemBridge URL.
3. List the tools from the client, then make one harmless read call before any mission.

Configuration only: this repository contains no secrets, tokens, or personal endpoints. Never commit a real pairing code or credential here.

## Maintenance status (2026-12-10)

- Eleven client adapters are documented; client UI and plan limits change often, so each adapter keeps its verify-in-your-version note.
- Validate after every edit: `python3 tools/validate_adapters.py` and `python3 -m unittest discover -s tests`.
- Companion tool counts live in the companion README, not duplicated here, to avoid stale numbers.

## 🔀 Workflows

These three diagrams show how MCP clients connect, how an adapter is installed step by step, and how it is verified that a configuration truly works, with no secrets in the repository.

### 1. Architecture

What changes between clients is the configuration file, its main key and the field names; the destination is the same: the local companion over `stdio` or the remote GemBridge endpoint over HTTPS with OAuth.

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 Per-client adapter in adapters"]
  B["🖱️ Cursor and VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode, Hermes and web clients"] --> E
  E --> F["💻 Local stdio path: companion on the same machine"]
  E --> G["🌐 Remote HTTPS path with OAuth and your own host"]
  F --> H["🧩 Companion tools"]
  G --> H
  H --> I["📋 Missions with verification and evidence"]
```

### 2. Workflow and step-by-step use

```mermaid
flowchart TD
  A["1. Read the companion README first"] --> B["2. Pick your client in the adapters folder"]
  B --> C{"Local or remote path?"}
  C -->|Local| D["3. Install the companion and copy the stdio snippet"]
  C -->|Remote| E["3. Copy the snippet and replace only the host placeholder"]
  D --> F["4. List the tools from the client"]
  E --> F
  F --> G["5. Make one harmless read call"]
  G --> H{"Did a real result come back?"}
  H -->|No| X["↩️ Check file, main key and client version"]
  X --> B
  H -->|Yes| I["✅ Start working missions"]
```

### 3. Verification and quality

A saved configuration is not proof: the evidence is the validator green, the tests passing, and a first real call from the client.

```mermaid
flowchart TD
  A["📥 New or edited adapter"] --> B["🧪 Run tools/validate_adapters.py"]
  B --> C{"Valid JSON, no secrets or personal endpoints?"}
  C -->|No| X["⛔ Fix the snippet, never paste a real token"]
  X --> B
  C -->|Yes| D["🧪 Run the tests with unittest"]
  D --> E{"Is companion tool coverage maintained?"}
  E -->|No| X
  E -->|Yes| F["🔎 First test in your client version"]
  F --> G{"Does it list tools and answer the read?"}
  G -->|No| Y["↩️ Adjust and leave the verify-in-your-version note"]
  Y --> B
  G -->|Yes| H["✅ Adapter verified with evidence"]
```

---

*Closing (review 2026-12-13): active and maintained by the house. Use: follow Start here and Validate; each adapter is tested before connecting it to an MCP client. No keys, tokens or private data in this README; secrets live outside the repository, in the secure vault. Author: Lucas Mateo Tabares Franco.*

## Spanish guide (farm metaphor)

Author: Lucas Mateo Tabares Franco.

Picture the farm: the chapter storehouse is the same, the GemBridge fork is the door with a temporary key, and the companion is the steward with a notebook and the companion's current tools (see its README). Changing platform —Gemini, Claude, Cursor, VS Code, OpenCode, Kimi, Raquel— is changing the worker or the visiting agronomist, not changing the storehouse or the steward.

That is why no repository was made per platform: MCP is already the common plug and almost no platform needs adapter code, only a different little configuration paper. This repository keeps those little papers, one per client, validated and without secrets, so the companion's core stays clean and dependency-free. The detail of the decision is in `DECISION.md`.

Two ways in: locally, the client starts `gembridge-companion` on the same machine; remotely, the client enters through the HTTPS door with OAuth to your own GemBridge, replacing `YOUR-GEMBRIDGE-HOST` with your address. Never commit a key, a pairing code, or a personal address you do not want public.

First test always: list tools and one harmless read call. That the configuration file exists proves nothing; the proof is that the tool responds. House rules on every platform: the producer never approves its own work, figures only with a source or marked to verify, nothing is published without the owner's word, and no secret or personal case in the storehouse. MIT license.

<!-- donaciones-lucas-mateo -->
## Support this project

This project is free and open source under its license, and it will stay that way. If you find it useful and want to support the work of Lucas Mateo Tabares Franco, you may make a voluntary donation. Donating is not required to use it, does not buy features or support, and does not change the license.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Cryptocurrency donation</summary>

- **USDT (BEP20 / BNB Smart Chain network):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin network):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 network; minimum deposit >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use only the network shown for each asset; sending on another network may cause loss of funds.
</details>
