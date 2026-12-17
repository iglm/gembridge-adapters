<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="gembridge-adapters — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml/badge.svg)](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/gembridge-adapters) [![Last commit](https://img.shields.io/github/last-commit/iglm/gembridge-adapters?style=flat-square&color=f59e0b)](https://github.com/iglm/gembridge-adapters/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>日本語</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Lucas Mateo Tabares Franco のプロフィール</a></p>

# gembridge-adapters

コードを複製することなく、異なるMCPクライアントから gembridge-companion とリモート GemBridge エンドポイントを使うための設定アダプター：クライアント間で変わるのはファイル、その主キー、フィールド名です。

**基礎、貢献、範囲：**基礎は GemBridge（mingzi206-gh の作品、MIT）とその家の companion です。本リポジトリの貢献は、実際のトークンなしで検証された、MCPクライアントごとの設定アダプターのみです。どのアダプターも本番に触れず、認証情報を保存しません：各自が自分のエンドポイントとキーをリポジトリの外に置きます。

## アーキテクチャの概要

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 検証済み設定"]
  B["🖱️ Cursor / VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode / Hermes"] --> E
  E --> F["🧩 ローカル companion"]
  E --> G["🌐 リモート OAuth エンドポイント"]
```

## 含まれるもの

| 経路 | いつ |
|---|---|
| ローカル `stdio` | クライアントが同じマシンで companion を起動する |
| リモート HTTPS + OAuth | クライアントがあなたの GemBridge エンドポイントに接続する |
| 検証 | バージョン管理されテスト済みのスニペット、実際のトークンなし |

## 2つの入り方

1. **ローカル（stdio）：**クライアントが同じマシンで `gembridge-companion` を起動します。まず companion リポジトリからインストールし、次にあなたのクライアント用のローカルスニペットをコピーします。
2. **リモート（HTTPS + OAuth）：**クライアントがあなたの GemBridge エンドポイントに接続します。`YOUR-GEMBRIDGE-HOST` をあなた自身のホストに置き換えてください。実際のトークン、ペアリングコード、公開したくない個人エンドポイントを決してコミットしないでください。

## アダプター

| クライアント | ローカル stdio | リモート HTTPS | フォルダ |
|---|---|---|---|
| Claude Code | `.mcp.json` | `.mcp.json` (type http) | `adapters/claude-code/` |
| Cursor | `.cursor/mcp.json` | 同じファイル、`url` | `adapters/cursor/` |
| VS Code / Copilot | `.vscode/mcp.json` (`servers`) | 同じファイル、type http | `adapters/vscode/` |
| OpenCode | `opencode.json` (`mcp.servers`) | 同じファイル、type remote | `adapters/opencode/` |
| Gemini CLI | `.gemini/settings.json` | 同じファイル、`httpUrl` | `adapters/gemini-cli/` |
| Kimi Code | `mcp.json` [あなたのバージョンで検証] | 同じファイル、`url` | `adapters/kimi-code/` |
| Windsurf / Devin | `mcp_config.json` | 同じファイル、`serverUrl` | `adapters/windsurf/` |
| Hermes Agent | `config.yaml` スニペット | 同じスニペット、url | `adapters/hermes/` |
| Claude web | — | URLによるカスタムコネクタ | `adapters/claude-web/` |
| Gemini web | — | URLによるカスタムコネクタ | `adapters/gemini-web/` |
| ChatGPT | — | カスタムMCPアプリ [プランを検証] | `adapters/chatgpt/` |

## 常に最初のテスト

どのクライアントでも：まずツールを一覧し、次に無害な読み取り呼び出しをします（例えば `workflow_mission_templates` や `workflow_mission_list`）。GemBridge ハブ経由では companion ツールは接頭辞付きで現れます。例：`workflow__workflow_mission_list`。保存された設定は証明ではありません。返ってきたツール結果が証明です。`prompts/first-test.md` を参照してください。

## すべてのアダプターと一緒に旅するルール

- 生産者は自分の仕事を決して承認しません。別の検証者が完了させます。
- 数字と用量は出典がある場合のみ、または `[por verificar]` とマークします。
- 所有者の言葉なしに何も公開されません。
- ワークスペースや設定に秘密、個人のケース、顧客データはありません。

## 検証

```bash
python3 tools/validate_adapters.py
python3 -m unittest discover -s tests
```

バリデーターはすべてのJSONスニペットを解析し、秘密らしく見える値と実在らしく見える個人エンドポイントを拒否し、文書化されたツールリストがこれらのアダプターでカバーされる companion ツールを含むか確認します。依存関係ゼロ。

スペイン語ガイド：[README.md](README.md)。MITライセンス。

## ここから始める

1. まず companion の README を読んでください：https://github.com/iglm/gembridge-companion
2. `adapters/` の下であなたのクライアントを選び、その設定をコピーし、エンドポイントのプレースホルダーだけをあなた自身の GemBridge URL に置き換えます。
3. クライアントからツールを一覧し、どのミッションの前にも無害な読み取り呼び出しをします。

設定のみ：本リポジトリには秘密、トークン、個人エンドポイントは含まれていません。実際のペアリングコードや認証情報をここに決してコミットしないでください。

## 保守状態（2026-12-10）

- 11のクライアントアダプターが文書化されています。クライアントのUIとプラン制限はよく変わるため、各アダプターは「あなたのバージョンで検証」の注記を保持します。
- 編集のたびに検証：`python3 tools/validate_adapters.py` と `python3 -m unittest discover -s tests`。
- companion のツール数は companion の README にあり、古い数字を避けるためここでは複製しません。

## 🔀 ワークフロー

この3つの図は、MCPクライアントがどう接続するか、アダプターがどうステップバイステップでインストールされるか、設定が本当に機能することをどう検証するかを示します。リポジトリに秘密はありません。

### 1. アーキテクチャ

クライアント間で変わるのは設定ファイル、その主キー、フィールド名です。目的地は同じです：`stdio` 経由のローカル companion、または OAuth 付き HTTPS 経由のリモート GemBridge エンドポイント。

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 adapters 内のクライアント別アダプター"]
  B["🖱️ Cursor と VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode、Hermes、ウェブクライアント"] --> E
  E --> F["💻 ローカル stdio 経路：同じマシンの companion"]
  E --> G["🌐 OAuth とあなた自身のホストによるリモート HTTPS 経路"]
  F --> H["🧩 companion ツール"]
  G --> H
  H --> I["📋 検証と証拠付きミッション"]
```

### 2. ワークフローとステップバイステップの使用

```mermaid
flowchart TD
  A["1. まず companion の README を読む"] --> B["2. adapters フォルダであなたのクライアントを選ぶ"]
  B --> C{"ローカル経路かリモート経路か？"}
  C -->|ローカル| D["3. companion をインストールし stdio スニペットをコピー"]
  C -->|リモート| E["3. スニペットをコピーしホストのプレースホルダーだけを置き換える"]
  D --> F["4. クライアントからツールを一覧する"]
  E --> F
  F --> G["5. 無害な読み取り呼び出しをする"]
  G --> H{"実際の結果が返ってきたか？"}
  H -->|いいえ| X["↩️ ファイル、主キー、クライアントのバージョンを確認"]
  X --> B
  H -->|はい| I["✅ ミッションの作業を始める"]
```

### 3. 検証と品質

保存された設定は証明ではありません。証拠は、緑のバリデーター、合格するテスト、そしてクライアントからの最初の実際の呼び出しです。

```mermaid
flowchart TD
  A["📥 新規または編集されたアダプター"] --> B["🧪 tools/validate_adapters.py を実行"]
  B --> C{"有効なJSONで、秘密や個人エンドポイントはないか？"}
  C -->|いいえ| X["⛔ スニペットを直す、実際のトークンを決して貼らない"]
  X --> B
  C -->|はい| D["🧪 unittest でテストを実行"]
  D --> E{"companion ツールのカバレッジは維持されているか？"}
  E -->|いいえ| X
  E -->|はい| F["🔎 あなたのクライアントバージョンで最初のテスト"]
  F --> G{"ツールを一覧し読み取りに応答するか？"}
  G -->|いいえ| Y["↩️ 調整し、あなたのバージョンで検証の注記を残す"]
  Y --> B
  G -->|はい| H["✅ 証拠付きで検証されたアダプター"]
```

---

*結び（2026-12-13 改訂）：アクティブで、家により保守されています。使い方：「ここから始める」と「検証」に従ってください。各アダプターはMCPクライアントに接続する前にテストされます。この README にキー、トークン、プライベートデータはありません。秘密はリポジトリの外、安全な保管庫にあります。著者：Lucas Mateo Tabares Franco。*

## スペイン語ガイド（農場の比喩）

著者：Lucas Mateo Tabares Franco。

農場を想像してください：章の倉庫は同じで、GemBridgeフォークは一時鍵の扉、companionはノートとcompanionの現行ツールを持つ執事です（そのREADME参照）。プラットフォームを変えること —Gemini、Claude、Cursor、VS Code、OpenCode、Kimi、Raquel— は、労働者や訪問農学者を変えることであって、倉庫や執事を変えることではありません。

だからプラットフォームごとにリポジトリは作られませんでした：MCPはすでに共通プラグであり、ほぼどのプラットフォームもアダプターコードを必要とせず、異なる設定の小紙片だけが必要です。本リポジトリはその小紙片をクライアントごとに1枚、検証済みで秘密なしに保管し、companionの核を清潔で依存なしに保ちます。決定の詳細は `DECISION.md` にあります。

入り方2つ：ローカルではクライアントが同じマシンで `gembridge-companion` を起動します。リモートではクライアントがOAuth付きHTTPSの扉からあなた自身のGemBridgeに入り、`YOUR-GEMBRIDGE-HOST` をあなたのアドレスに置き換えます。キー、ペアリングコード、公開したくない個人アドレスを決してコミットしないでください。

常に最初のテスト：ツールの一覧と無害な読み取り呼び出し1回。設定ファイルが存在することは何も証明しません。証明はツールが応答することです。すべてのプラットフォームでの家のルール：生産者は自分を承認せず、数字は出典付きか要検証マーク付きのみ、所有者の言葉なしに何も公開されず、倉庫に秘密や個人ケースはありません。MITライセンス。

<!-- donaciones-lucas-mateo -->
## このプロジェクトを支援する

このプロジェクトはそのライセンスの下で無料かつオープンソースであり、今後もそうあり続けます。役に立つと感じ、Lucas Mateo Tabares Franco の仕事を支援したい場合は、任意の寄付ができます。寄付は使用の条件ではなく、機能やサポートを買うものでもなく、ライセンスを変更するものでもありません。

- **Binance Pay ID（Binance UID）：** `73300140`

<details>
<summary>暗号資産での寄付</summary>

- **USDT（BEP20 / BNB Smart Chain ネットワーク）：** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC（Bitcoin ネットワーク）：** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX（Tron / TRC20 ネットワーク；最低入金 >0.99 TRX）：** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

各資産に示されたネットワークのみを使用してください。別のネットワークで送ると資金を失う可能性があります。
</details>
