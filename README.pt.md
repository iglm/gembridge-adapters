<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="gembridge-adapters — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml/badge.svg)](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/gembridge-adapters) [![Last commit](https://img.shields.io/github/last-commit/iglm/gembridge-adapters?style=flat-square&color=f59e0b)](https://github.com/iglm/gembridge-adapters/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Português</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Perfil de Lucas Mateo Tabares Franco</a></p>

# gembridge-adapters

Adaptadores de configuração para usar o gembridge-companion e um endpoint remoto GemBridge a partir de distintos clientes MCP, sem duplicar código: o que muda entre clientes é o arquivo, sua chave principal e os nomes de campo.

**Base, aporte e alcance:** a base é o GemBridge (obra de mingzi206-gh, MIT) e seu companion da casa; o aporte deste repo são apenas os adaptadores de configuração por cliente MCP, validados sem tokens reais. Nenhum adaptador toca produção nem guarda credenciais: cada um põe seu próprio endpoint e sua chave fora do repo.

## Arquitetura num olhar

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 Configuração validada"]
  B["🖱️ Cursor / VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode / Hermes"] --> E
  E --> F["🧩 Companion local"]
  E --> G["🌐 Endpoint remoto OAuth"]
```

## O que inclui

| Via | Quando |
|---|---|
| Local `stdio` | O cliente arranca o companion na mesma máquina |
| Remota HTTPS + OAuth | O cliente conecta ao seu endpoint GemBridge |
| Validação | Snippets versionados e testados, sem tokens reais |

## Duas formas de entrar

1. **Local (stdio):** o cliente arranca o `gembridge-companion` na mesma máquina. Instale-o primeiro a partir do repo do companion e depois copie o snippet local para o seu cliente.
2. **Remota (HTTPS + OAuth):** o cliente conecta ao seu endpoint GemBridge. Substitua `YOUR-GEMBRIDGE-HOST` pelo seu próprio host. Nunca suba para o git um token real, um código de emparelhamento nem um endpoint pessoal que você não queira público.

## Adaptadores

| Cliente | Local stdio | Remota HTTPS | Pasta |
|---|---|---|---|
| Claude Code | `.mcp.json` | `.mcp.json` (type http) | `adapters/claude-code/` |
| Cursor | `.cursor/mcp.json` | mesmo arquivo, `url` | `adapters/cursor/` |
| VS Code / Copilot | `.vscode/mcp.json` (`servers`) | mesmo arquivo, type http | `adapters/vscode/` |
| OpenCode | `opencode.json` (`mcp.servers`) | mesmo arquivo, type remote | `adapters/opencode/` |
| Gemini CLI | `.gemini/settings.json` | mesmo arquivo, `httpUrl` | `adapters/gemini-cli/` |
| Kimi Code | `mcp.json` [verifique na sua versão] | mesmo arquivo, `url` | `adapters/kimi-code/` |
| Windsurf / Devin | `mcp_config.json` | mesmo arquivo, `serverUrl` | `adapters/windsurf/` |
| Hermes Agent | snippet `config.yaml` | mesmo snippet, url | `adapters/hermes/` |
| Claude web | — | conector personalizado por URL | `adapters/claude-web/` |
| Gemini web | — | conector personalizado por URL | `adapters/gemini-web/` |
| ChatGPT | — | app MCP personalizado [verifique o plano] | `adapters/chatgpt/` |

## Primeira prova, sempre

Seja qual for o cliente: primeiro liste as ferramentas e depois faça uma chamada de leitura inofensiva (por exemplo `workflow_mission_templates` ou `workflow_mission_list`). Através de um hub GemBridge as ferramentas do companion aparecem com prefixo, p. ex. `workflow__workflow_mission_list`. Uma configuração guardada não é prova; um resultado de ferramenta devolvido é. Veja `prompts/first-test.md`.

## Regras que viajam com cada adaptador

- O produtor nunca aprova o próprio trabalho; um verificador distinto completa.
- Números e doses só com fonte, ou marcados `[por verificar]`.
- Nada se publica sem a palavra do dono.
- Sem segredos, casos pessoais nem dados de clientes no workspace nem nas configurações.

## Validar

```bash
python3 tools/validate_adapters.py
python3 -m unittest discover -s tests
```

O validador analisa cada snippet JSON, recusa valores com aparência de segredo e endpoints pessoais com aparência real, e confere que a lista documentada de ferramentas cubra as ferramentas do companion amparadas por estes adaptadores. Zero dependências.

Guia em espanhol: [README.md](README.md). Licença MIT.

## Comece aqui

1. Leia primeiro o README do companion: https://github.com/iglm/gembridge-companion
2. Escolha seu cliente em `adapters/`, copie sua configuração e substitua apenas o marcador de endpoint pela sua própria URL do GemBridge.
3. Liste as ferramentas a partir do cliente e depois faça uma chamada de leitura inofensiva antes de qualquer missão.

Só configuração: este repositório não contém segredos, tokens nem endpoints pessoais. Nunca suba aqui um código de emparelhamento nem uma credencial real.

## Estado de manutenção (2026-12-10)

- Onze adaptadores de cliente estão documentados; a interface do cliente e os limites de plano mudam com frequência, então cada adaptador conserva sua nota de verificar na sua versão.
- Valide após cada edição: `python3 tools/validate_adapters.py` e `python3 -m unittest discover -s tests`.
- As contagens de ferramentas do companion vivem no README do companion, não duplicadas aqui, para evitar números obsoletos.

## 🔀 Fluxos de trabalho

Estes três diagramas mostram como os clientes MCP se conectam, como um adaptador se instala passo a passo e como se verifica que uma configuração funciona de verdade, sem segredos no repositório.

### 1. Arquitetura

O que muda entre clientes é o arquivo de configuração, sua chave principal e os nomes de campo; o destino é o mesmo: o companion local por `stdio` ou o endpoint remoto GemBridge por HTTPS com OAuth.

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 Adaptador por cliente em adapters"]
  B["🖱️ Cursor e VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode, Hermes e clientes web"] --> E
  E --> F["💻 Via local stdio: companion na mesma máquina"]
  E --> G["🌐 Via remota HTTPS com OAuth e seu próprio host"]
  F --> H["🧩 Ferramentas do companion"]
  G --> H
  H --> I["📋 Missões com verificação e evidência"]
```

### 2. Fluxo de trabalho e uso passo a passo

```mermaid
flowchart TD
  A["1. Ler primeiro o README do companion"] --> B["2. Escolher seu cliente na pasta adapters"]
  B --> C{"Via local ou remota?"}
  C -->|Local| D["3. Instalar o companion e copiar o snippet stdio"]
  C -->|Remota| E["3. Copiar o snippet e substituir apenas o marcador de host"]
  D --> F["4. Listar as ferramentas a partir do cliente"]
  E --> F
  F --> G["5. Fazer uma chamada de leitura inofensiva"]
  G --> H{"Respondeu um resultado real?"}
  H -->|Não| X["↩️ Revisar arquivo, chave principal e versão do cliente"]
  X --> B
  H -->|Sim| I["✅ Começar a trabalhar missões"]
```

### 3. Verificação e qualidade

Uma configuração guardada não é prova: a evidência é o validador verde, os testes passando e uma primeira chamada real a partir do cliente.

```mermaid
flowchart TD
  A["📥 Adaptador novo ou editado"] --> B["🧪 Executar tools/validate_adapters.py"]
  B --> C{"JSON válido, sem segredos nem endpoints pessoais?"}
  C -->|Não| X["⛔ Corrigir o snippet, nunca colar um token real"]
  X --> B
  C -->|Sim| D["🧪 Executar os testes com unittest"]
  D --> E{"A cobertura de ferramentas do companion se mantém?"}
  E -->|Não| X
  E -->|Sim| F["🔎 Primeira prova na sua versão do cliente"]
  F --> G{"Lista ferramentas e responde à leitura?"}
  G -->|Não| Y["↩️ Ajustar e deixar a nota de verificar na sua versão"]
  Y --> B
  G -->|Sim| H["✅ Adaptador verificado com evidência"]
```

---

*Fechamento (revisão 2026-12-13): ativo e em manutenção pela casa. Uso: seguir Comece aqui e Validar; cada adaptador é testado antes de conectá-lo a um cliente MCP. Sem chaves, tokens nem dados privados neste README; os segredos vivem fora do repositório, no cofre seguro. Autor: Lucas Mateo Tabares Franco.*

## Guia em espanhol (metáfora da fazenda)

Autor: Lucas Mateo Tabares Franco.

Imagine a fazenda: o depósito de capítulos é o mesmo, o fork GemBridge é a porta com chave temporária e o companion é o mordomo com caderneta e as ferramentas vigentes do companion (ver seu README). Mudar de plataforma —Gemini, Claude, Cursor, VS Code, OpenCode, Kimi, Raquel— é mudar de trabalhador ou de agrônomo visitante, não mudar de depósito nem de mordomo.

Por isso não se fez um repositório por plataforma: MCP já é o plugue comum e quase nenhuma plataforma precisa de código adaptador, só um papelzinho de configuração distinto. Este repositório guarda esses papelzinhos, um por cliente, validados e sem segredos, para que o núcleo do companion siga limpo e sem dependências. O detalhe da decisão está em `DECISION.md`.

Duas formas de entrar: em local, o cliente arranca o `gembridge-companion` na mesma máquina; em remoto, o cliente entra pela porta HTTPS com OAuth ao seu próprio GemBridge, substituindo `YOUR-GEMBRIDGE-HOST` pelo seu endereço. Nunca suba para o git uma chave, um código de emparelhamento nem um endereço pessoal que você não queira público.

Primeira prova sempre: listar ferramentas e uma chamada inofensiva de leitura. Que o arquivo de configuração exista não prova nada; a prova é que a ferramenta responda. Regras da casa em todas as plataformas: quem produz não se aprova, números só com fonte ou marcados por verificar, nada se publica sem a palavra do dono e nenhum segredo nem caso pessoal no depósito. Licença MIT.

<!-- donaciones-lucas-mateo -->
## Apoie este projeto

Este projeto é gratuito e de código aberto sob a sua licença, e assim continuará. Se você o achar útil e quiser apoiar o trabalho de Lucas Mateo Tabares Franco, pode fazer uma doação voluntária. Doar não é requisito para usá-lo, não compra funções nem suporte e não muda a licença.

- **ID do Binance Pay (UID da Binance):** `73300140`

<details>
<summary>Doação em criptomoedas</summary>

- **USDT (rede BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (rede Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (rede Tron / TRC20; depósito mínimo >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use apenas a rede indicada para cada ativo; enviar por outra rede pode causar a perda dos fundos.
</details>
