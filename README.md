<p align="center"><img src="assets/readme-hero.svg" alt="gembridge-adapters — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml/badge.svg)](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/gembridge-adapters) [![Last commit](https://img.shields.io/github/last-commit/iglm/gembridge-adapters?style=flat-square&color=f59e0b)](https://github.com/iglm/gembridge-adapters/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Español</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Perfil de Lucas Mateo Tabares Franco</a></p>

# gembridge-adapters

Adaptadores de configuración para usar gembridge-companion y un endpoint remoto GemBridge desde distintos clientes MCP, sin duplicar código: lo que cambia entre clientes es el archivo, su clave principal y los nombres de campo.

**Base, aporte y alcance:** la base es GemBridge (obra de mingzi206-gh, MIT) y su companion de la casa; el aporte de este repo son solo los adaptadores de configuración por cliente MCP, validados sin tokens reales. Ningún adaptador toca producción ni guarda credenciales: cada quien pone su propio endpoint y su clave fuera del repo.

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

## 🔀 Flujos de trabajo

Estos tres diagramas muestran cómo se conectan los clientes MCP, cómo se
instala un adaptador paso a paso y cómo se verifica que una configuración
funciona de verdad, sin secretos en el repositorio.

### 1. Arquitectura

Lo que cambia entre clientes es el archivo de configuración, su clave
principal y los nombres de campo; el destino es el mismo: el companion
local por `stdio` o el endpoint remoto GemBridge por HTTPS con OAuth.

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 Adaptador por cliente en adapters"]
  B["🖱️ Cursor y VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode, Hermes y clientes web"] --> E
  E --> F["💻 Vía local stdio: companion en la misma máquina"]
  E --> G["🌐 Vía remota HTTPS con OAuth y tu propio host"]
  F --> H["🧩 Herramientas del companion"]
  G --> H
  H --> I["📋 Misiones con verificación y evidencia"]
```

### 2. Flujo de trabajo y uso paso a paso

```mermaid
flowchart TD
  A["1. Leer primero el README del companion"] --> B["2. Elegir tu cliente en la carpeta adapters"]
  B --> C{"¿Vía local o remota?"}
  C -->|Local| D["3. Instalar el companion y copiar el snippet stdio"]
  C -->|Remota| E["3. Copiar el snippet y reemplazar solo el marcador de host"]
  D --> F["4. Listar las herramientas desde el cliente"]
  E --> F
  F --> G["5. Hacer una llamada de lectura inofensiva"]
  G --> H{"¿Respondió un resultado real?"}
  H -->|No| X["↩️ Revisar archivo, clave principal y versión del cliente"]
  X --> B
  H -->|Sí| I["✅ Empezar a trabajar misiones"]
```

### 3. Verificación y calidad

Una configuración guardada no es prueba: la evidencia es el validador en
verde, las pruebas pasando y una primera llamada real desde el cliente.

```mermaid
flowchart TD
  A["📥 Adaptador nuevo o editado"] --> B["🧪 Ejecutar tools/validate_adapters.py"]
  B --> C{"¿JSON válido, sin secretos ni endpoints personales?"}
  C -->|No| X["⛔ Corregir el snippet, nunca pegar un token real"]
  X --> B
  C -->|Sí| D["🧪 Ejecutar las pruebas con unittest"]
  D --> E{"¿La cobertura de herramientas del companion se mantiene?"}
  E -->|No| X
  E -->|Sí| F["🔎 Primera prueba en tu versión del cliente"]
  F --> G{"¿Lista herramientas y responde la lectura?"}
  G -->|No| Y["↩️ Ajustar y dejar la nota de verificar en tu versión"]
  Y --> B
  G -->|Sí| H["✅ Adaptador verificado con evidencia"]
```

---

*Cierre (revisión 2026-12-13): activo y en mantenimiento por la casa. Uso: seguir Start here y Validate; cada adaptador se prueba antes de conectarlo a un cliente MCP. Sin claves, tokens ni datos privados en este README; los secretos viven fuera del repositorio, en el almacén seguro. Autor: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Apoya este proyecto

Este proyecto es gratuito y de código abierto bajo su licencia, y seguirá siéndolo. Si te resulta útil y quieres apoyar el trabajo de Lucas Mateo Tabares Franco, puedes hacer una donación voluntaria. Donar no es requisito para usarlo, no compra funciones ni soporte, y no cambia la licencia.

- **Binance Pay ID (UID de Binance):** `73300140`

<details>
<summary>Donación con criptomonedas</summary>

- **USDT (red BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (red Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (red Tron / TRC20; depósito mínimo >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Usa únicamente la red indicada para cada activo; enviar por otra red puede causar la pérdida de los fondos.
</details>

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
