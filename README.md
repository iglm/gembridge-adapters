<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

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

## Dos formas de entrar

1. **Local (stdio):** el cliente arranca `gembridge-companion` en la misma máquina. Instálalo primero desde el repo del companion y luego copia el snippet local para tu cliente.
2. **Remota (HTTPS + OAuth):** el cliente conecta a tu endpoint GemBridge. Reemplaza `YOUR-GEMBRIDGE-HOST` por tu propio host. Nunca subas a git un token real, un código de emparejamiento ni un endpoint personal que no quieras público.

## Adaptadores

| Cliente | Local stdio | Remota HTTPS | Carpeta |
|---|---|---|---|
| Claude Code | `.mcp.json` | `.mcp.json` (type http) | `adapters/claude-code/` |
| Cursor | `.cursor/mcp.json` | mismo archivo, `url` | `adapters/cursor/` |
| VS Code / Copilot | `.vscode/mcp.json` (`servers`) | mismo archivo, type http | `adapters/vscode/` |
| OpenCode | `opencode.json` (`mcp.servers`) | mismo archivo, type remote | `adapters/opencode/` |
| Gemini CLI | `.gemini/settings.json` | mismo archivo, `httpUrl` | `adapters/gemini-cli/` |
| Kimi Code | `mcp.json` [verifica en tu versión] | mismo archivo, `url` | `adapters/kimi-code/` |
| Windsurf / Devin | `mcp_config.json` | mismo archivo, `serverUrl` | `adapters/windsurf/` |
| Hermes Agent | snippet `config.yaml` | mismo snippet, url | `adapters/hermes/` |
| Claude web | — | conector personalizado por URL | `adapters/claude-web/` |
| Gemini web | — | conector personalizado por URL | `adapters/gemini-web/` |
| ChatGPT | — | app MCP personalizada [verifica el plan] | `adapters/chatgpt/` |

## Primera prueba, siempre

Sea cual sea el cliente: primero lista las herramientas y luego haz una llamada de lectura inofensiva (por ejemplo `workflow_mission_templates` o `workflow_mission_list`). A través de un hub GemBridge las herramientas del companion aparecen con prefijo, p. ej. `workflow__workflow_mission_list`. Una configuración guardada no es prueba; un resultado de herramienta devuelto sí lo es. Véase `prompts/first-test.md`.

## Reglas que viajan con cada adaptador

- El productor nunca aprueba su propio trabajo; un verificador distinto completa.
- Cifras y dosis solo con fuente, o marcadas `[por verificar]`.
- Nada se publica sin palabra del dueño.
- Sin secretos, casos personales ni datos de clientes en el workspace ni en las configuraciones.

## Validar

```bash
python3 tools/validate_adapters.py
python3 -m unittest discover -s tests
```

El validador analiza cada snippet JSON, rechaza valores con apariencia de secreto y endpoints personales con apariencia real, y comprueba que la lista documentada de herramientas cubra las herramientas del companion amparadas por estos adaptadores. Cero dependencias.

Guía en español: este mismo [README.md](README.md). Licencia MIT.

## Empieza aquí

1. Lee primero el README del companion: https://github.com/iglm/gembridge-companion
2. Elige tu cliente en `adapters/`, copia su configuración y reemplaza solo el marcador de endpoint por tu propia URL de GemBridge.
3. Lista las herramientas desde el cliente y luego haz una llamada de lectura inofensiva antes de cualquier misión.

Solo configuración: este repositorio no contiene secretos, tokens ni endpoints personales. Nunca subas aquí un código de emparejamiento ni una credencial real.

## Estado de mantenimiento (2026-12-10)

- Once adaptadores de cliente están documentados; la interfaz del cliente y los límites de plan cambian a menudo, así que cada adaptador conserva su nota de verificar en tu versión.
- Valida tras cada edición: `python3 tools/validate_adapters.py` y `python3 -m unittest discover -s tests`.
- Los conteos de herramientas del companion viven en el README del companion, no duplicados aquí, para evitar números obsoletos.

## 🔀 Flujos de trabajo

Estos tres diagramas muestran cómo se conectan los clientes MCP, cómo se instala un adaptador paso a paso y cómo se verifica que una configuración funciona de verdad, sin secretos en el repositorio.

### 1. Arquitectura

Lo que cambia entre clientes es el archivo de configuración, su clave principal y los nombres de campo; el destino es el mismo: el companion local por `stdio` o el endpoint remoto GemBridge por HTTPS con OAuth.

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

Una configuración guardada no es prueba: la evidencia es el validador en verde, las pruebas pasando y una primera llamada real desde el cliente.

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

*Cierre (revisión 2026-12-13): activo y en mantenimiento por la casa. Uso: seguir Empieza aquí y Validar; cada adaptador se prueba antes de conectarlo a un cliente MCP. Sin claves, tokens ni datos privados en este README; los secretos viven fuera del repositorio, en el almacén seguro. Autor: Lucas Mateo Tabares Franco.*

## Guía en español (metáfora de la finca)

Autor: Lucas Mateo Tabares Franco.

Imagina la finca: la bodega de capítulos es la misma, el fork GemBridge es la puerta con llave temporal y el companion es el mayordomo con libreta y las herramientas vigentes del companion (ver su README). Cambiar de plataforma —Gemini, Claude, Cursor, VS Code, OpenCode, Kimi, Raquel— es cambiar de trabajador o de agrónomo visitante, no cambiar de bodega ni de mayordomo.

Por eso no se hizo un repositorio por plataforma: MCP ya es el enchufe común y casi ninguna plataforma necesita código adaptador, solo un papelito de configuración distinto. Este repositorio guarda esos papelitos, uno por cliente, validados y sin secretos, para que el núcleo del companion siga limpio y sin dependencias. El detalle de la decisión está en `DECISION.md`.

Dos formas de entrar: en local, el cliente arranca `gembridge-companion` en la misma máquina; en remoto, el cliente entra por la puerta HTTPS con OAuth a tu propio GemBridge, reemplazando `YOUR-GEMBRIDGE-HOST` por tu dirección. Nunca subas a git una clave, un código de emparejamiento ni una dirección personal que no quieras pública.

Primera prueba siempre: listar herramientas y una llamada inocua de lectura. Que el archivo de configuración exista no prueba nada; la prueba es que la herramienta responda. Reglas de la casa en todas las plataformas: quien produce no se aprueba, cifras solo con fuente o marcadas por verificar, nada se publica sin palabra del dueño y ningún secreto ni caso personal en la bodega. Licencia MIT.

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
