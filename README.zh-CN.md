<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="gembridge-adapters — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml/badge.svg)](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/gembridge-adapters) [![Last commit](https://img.shields.io/github/last-commit/iglm/gembridge-adapters?style=flat-square&color=f59e0b)](https://github.com/iglm/gembridge-adapters/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>中文简体</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Lucas Mateo Tabares Franco 的个人主页</a></p>

# gembridge-adapters

用于从不同 MCP 客户端使用 gembridge-companion 和远程 GemBridge 端点的配置适配器，无需复制代码：客户端之间变化的是文件、其主键和字段名。

**基础、贡献与范围：**基础是 GemBridge（mingzi206-gh 的作品，MIT）及其本家的 companion；本仓库的贡献只是每个 MCP 客户端的配置适配器，用无真实令牌的方式验证。没有任何适配器触及生产环境或保存凭据：每个人把自己的端点和密钥放在仓库之外。

## 架构一览

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 已验证的配置"]
  B["🖱️ Cursor / VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode / Hermes"] --> E
  E --> F["🧩 本地 companion"]
  E --> G["🌐 远程 OAuth 端点"]
```

## 包含内容

| 路径 | 何时 |
|---|---|
| 本地 `stdio` | 客户端在同一台机器上启动 companion |
| 远程 HTTPS + OAuth | 客户端连接到你的 GemBridge 端点 |
| 验证 | 已版本化、已测试的片段，无真实令牌 |

## 两种进入方式

1. **本地（stdio）：**客户端在同一台机器上启动 `gembridge-companion`。先从 companion 仓库安装它，然后复制你客户端的本地片段。
2. **远程（HTTPS + OAuth）：**客户端连接到你的 GemBridge 端点。把 `YOUR-GEMBRIDGE-HOST` 替换为你自己的主机。切勿提交真实令牌、配对码或你不想公开的个人端点。

## 适配器

| 客户端 | 本地 stdio | 远程 HTTPS | 文件夹 |
|---|---|---|---|
| Claude Code | `.mcp.json` | `.mcp.json` (type http) | `adapters/claude-code/` |
| Cursor | `.cursor/mcp.json` | 同一文件，`url` | `adapters/cursor/` |
| VS Code / Copilot | `.vscode/mcp.json` (`servers`) | 同一文件，type http | `adapters/vscode/` |
| OpenCode | `opencode.json` (`mcp.servers`) | 同一文件，type remote | `adapters/opencode/` |
| Gemini CLI | `.gemini/settings.json` | 同一文件，`httpUrl` | `adapters/gemini-cli/` |
| Kimi Code | `mcp.json` [在你的版本中验证] | 同一文件，`url` | `adapters/kimi-code/` |
| Windsurf / Devin | `mcp_config.json` | 同一文件，`serverUrl` | `adapters/windsurf/` |
| Hermes Agent | `config.yaml` 片段 | 同一片段，url | `adapters/hermes/` |
| Claude web | — | 按 URL 的自定义连接器 | `adapters/claude-web/` |
| Gemini web | — | 按 URL 的自定义连接器 | `adapters/gemini-web/` |
| ChatGPT | — | 自定义 MCP 应用 [验证套餐] | `adapters/chatgpt/` |

## 始终先做第一次测试

无论哪个客户端：先列出工具，然后做一次无害的读取调用（例如 `workflow_mission_templates` 或 `workflow_mission_list`）。通过 GemBridge 中枢，companion 工具会带前缀出现，例如 `workflow__workflow_mission_list`。保存的配置不是证明；返回的工具结果才是。见 `prompts/first-test.md`。

## 随每个适配器同行的规则

- 生产者从不批准自己的工作；由不同的验证者完成。
- 数字和剂量只能带来源，或标记 `[por verificar]`。
- 没有所有者的话，什么都不发布。
- 工作区或配置中不得有秘密、个人案例或客户数据。

## 验证

```bash
python3 tools/validate_adapters.py
python3 -m unittest discover -s tests
```

验证器解析每个 JSON 片段，拒绝看似秘密的值和看似真实的个人端点，并检查文档化的工具列表是否涵盖这些适配器所覆盖的 companion 工具。零依赖。

西班牙语指南：[README.md](README.md)。MIT 许可证。

## 从这里开始

1. 先读 companion 的 README：https://github.com/iglm/gembridge-companion
2. 在 `adapters/` 下选择你的客户端，复制其配置，只把端点占位符替换为你自己的 GemBridge URL。
3. 从客户端列出工具，然后在任何任务之前做一次无害的读取调用。

仅配置：本仓库不包含秘密、令牌或个人端点。切勿在此提交真实配对码或凭据。

## 维护状态（2026-12-10）

- 已记录十一个客户端适配器；客户端界面和套餐限制经常变化，因此每个适配器都保留其「在你的版本中验证」的说明。
- 每次编辑后验证：`python3 tools/validate_adapters.py` 和 `python3 -m unittest discover -s tests`。
- companion 的工具计数在 companion 的 README 中，不在此重复，以免数字过期。

## 🔀 工作流

这三张图展示 MCP 客户端如何连接、适配器如何逐步安装，以及如何验证配置真的有效，仓库中没有任何秘密。

### 1. 架构

客户端之间变化的是配置文件、其主键和字段名；目的地是同一个：通过 `stdio` 的本地 companion，或通过带 OAuth 的 HTTPS 的远程 GemBridge 端点。

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 adapters 中按客户端的适配器"]
  B["🖱️ Cursor 和 VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode、Hermes 和网页客户端"] --> E
  E --> F["💻 本地 stdio 路径：同一台机器上的 companion"]
  E --> G["🌐 带 OAuth 和你自己主机的远程 HTTPS 路径"]
  F --> H["🧩 companion 工具"]
  G --> H
  H --> I["📋 带验证和证据的任务"]
```

### 2. 工作流与逐步使用

```mermaid
flowchart TD
  A["1. 先读 companion 的 README"] --> B["2. 在 adapters 文件夹中选择你的客户端"]
  B --> C{"本地还是远程路径？"}
  C -->|本地| D["3. 安装 companion 并复制 stdio 片段"]
  C -->|远程| E["3. 复制片段，只替换主机占位符"]
  D --> F["4. 从客户端列出工具"]
  E --> F
  F --> G["5. 做一次无害的读取调用"]
  G --> H{"返回真实结果了吗？"}
  H -->|否| X["↩️ 检查文件、主键和客户端版本"]
  X --> B
  H -->|是| I["✅ 开始处理任务"]
```

### 3. 验证与质量

保存的配置不是证明：证据是验证器变绿、测试通过，以及从客户端发出的第一次真实调用。

```mermaid
flowchart TD
  A["📥 新增或编辑的适配器"] --> B["🧪 运行 tools/validate_adapters.py"]
  B --> C{"JSON 有效，无秘密或个人端点？"}
  C -->|否| X["⛔ 修正片段，切勿粘贴真实令牌"]
  X --> B
  C -->|是| D["🧪 用 unittest 运行测试"]
  D --> E{"companion 工具覆盖率保持了吗？"}
  E -->|否| X
  E -->|是| F["🔎 在你的客户端版本中第一次测试"]
  F --> G{"它列出工具并回应读取吗？"}
  G -->|否| Y["↩️ 调整并留下在你的版本中验证的说明"]
  Y --> B
  G -->|是| H["✅ 适配器已凭证据验证"]
```

---

*结语（2026-12-13 修订）：活跃并由本家维护。用法：遵循「从这里开始」和「验证」；每个适配器在连接到 MCP 客户端之前先测试。本 README 中没有密钥、令牌或私有数据；秘密存放在仓库之外的安全保管库中。作者：Lucas Mateo Tabares Franco。*

## 西班牙语指南（农场比喻）

作者：Lucas Mateo Tabares Franco。

想象这个农场：章节仓库是同一个，GemBridge fork 是带临时钥匙的门，companion 是拿着笔记本和 companion 现行工具的管家（见其 README）。更换平台 —Gemini、Claude、Cursor、VS Code、OpenCode、Kimi、Raquel— 是更换工人或来访的农艺师，不是更换仓库或管家。

因此没有为每个平台做一个仓库：MCP 已经是共同的插头，几乎没有平台需要适配器代码，只需要一张不同的配置小纸条。本仓库保存这些小纸条，每个客户端一张，经验证且无秘密，使 companion 的核心保持干净、无依赖。决定的详情在 `DECISION.md`。

两种进入方式：本地，客户端在同一台机器上启动 `gembridge-companion`；远程，客户端通过带 OAuth 的 HTTPS 门进入你自己的 GemBridge，把 `YOUR-GEMBRIDGE-HOST` 替换为你的地址。切勿提交密钥、配对码或你不想公开的个人地址。

始终先做第一次测试：列出工具和一次无害的读取调用。配置文件存在什么也证明不了；证明是工具作出回应。所有平台的家规：生产者从不批准自己的工作，数字只能带来源或标记待验证，没有所有者的话什么都不发布，仓库里没有秘密或个人案例。MIT 许可证。

<!-- donaciones-lucas-mateo -->
## 支持本项目

本项目在其许可证下免费且开源，并将一直如此。如果你觉得它有用，并想支持 Lucas Mateo Tabares Franco 的工作，可以自愿捐赠。捐赠不是使用它的前提，不购买功能或支持，也不改变许可证。

- **Binance Pay ID（Binance UID）：** `73300140`

<details>
<summary>加密货币捐赠</summary>

- **USDT（BEP20 / BNB Smart Chain 网络）：** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC（Bitcoin 网络）：** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX（Tron / TRC20 网络；最低存款 >0.99 TRX）：** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

请只使用每个资产所示的网络；通过其他网络发送可能导致资金损失。
</details>
