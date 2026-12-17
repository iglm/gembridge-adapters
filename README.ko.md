<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="gembridge-adapters — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml/badge.svg)](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/gembridge-adapters) [![Last commit](https://img.shields.io/github/last-commit/iglm/gembridge-adapters?style=flat-square&color=f59e0b)](https://github.com/iglm/gembridge-adapters/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>한국어</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Lucas Mateo Tabares Franco의 프로필</a></p>

# gembridge-adapters

코드를 복제하지 않고 서로 다른 MCP 클라이언트에서 gembridge-companion과 원격 GemBridge 엔드포인트를 쓰기 위한 구성 어댑터: 클라이언트 간에 바뀌는 것은 파일, 그 주 키, 필드 이름입니다.

**기반, 기여, 범위:** 기반은 GemBridge(mingzi206-gh의 작품, MIT)와 그 집의 companion입니다. 이 저장소의 기여는 실제 토큰 없이 검증된 MCP 클라이언트별 구성 어댑터뿐입니다. 어떤 어댑터도 운영 환경을 건드리지 않고 자격 증명을 저장하지 않습니다: 각자 자기 엔드포인트와 키를 저장소 밖에 둡니다.

## 한눈에 보는 아키텍처

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 검증된 구성"]
  B["🖱️ Cursor / VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode / Hermes"] --> E
  E --> F["🧩 로컬 companion"]
  E --> G["🌐 원격 OAuth 엔드포인트"]
```

## 포함 내용

| 경로 | 언제 |
|---|---|
| 로컬 `stdio` | 클라이언트가 같은 기계에서 companion을 시작한다 |
| 원격 HTTPS + OAuth | 클라이언트가 당신의 GemBridge 엔드포인트에 연결한다 |
| 검증 | 버전 관리되고 테스트된 스니펫, 실제 토큰 없음 |

## 두 가지 들어가는 방법

1. **로컬(stdio):** 클라이언트가 같은 기계에서 `gembridge-companion`을 시작합니다. 먼저 companion 저장소에서 설치한 뒤, 당신의 클라이언트용 로컬 스니펫을 복사하세요.
2. **원격(HTTPS + OAuth):** 클라이언트가 당신의 GemBridge 엔드포인트에 연결합니다. `YOUR-GEMBRIDGE-HOST`를 당신 자신의 호스트로 바꾸세요. 실제 토큰, 페어링 코드, 공개하고 싶지 않은 개인 엔드포인트를 결코 커밋하지 마세요.

## 어댑터

| 클라이언트 | 로컬 stdio | 원격 HTTPS | 폴더 |
|---|---|---|---|
| Claude Code | `.mcp.json` | `.mcp.json` (type http) | `adapters/claude-code/` |
| Cursor | `.cursor/mcp.json` | 같은 파일, `url` | `adapters/cursor/` |
| VS Code / Copilot | `.vscode/mcp.json` (`servers`) | 같은 파일, type http | `adapters/vscode/` |
| OpenCode | `opencode.json` (`mcp.servers`) | 같은 파일, type remote | `adapters/opencode/` |
| Gemini CLI | `.gemini/settings.json` | 같은 파일, `httpUrl` | `adapters/gemini-cli/` |
| Kimi Code | `mcp.json` [당신의 버전에서 검증] | 같은 파일, `url` | `adapters/kimi-code/` |
| Windsurf / Devin | `mcp_config.json` | 같은 파일, `serverUrl` | `adapters/windsurf/` |
| Hermes Agent | `config.yaml` 스니펫 | 같은 스니펫, url | `adapters/hermes/` |
| Claude web | — | URL로 사용자 지정 커넥터 | `adapters/claude-web/` |
| Gemini web | — | URL로 사용자 지정 커넥터 | `adapters/gemini-web/` |
| ChatGPT | — | 사용자 지정 MCP 앱 [요금제 검증] | `adapters/chatgpt/` |

## 항상 첫 번째 테스트

어떤 클라이언트든: 먼저 도구를 나열한 뒤 무해한 읽기 호출을 하세요(예: `workflow_mission_templates` 또는 `workflow_mission_list`). GemBridge 허브를 통하면 companion 도구가 접두사와 함께 나타납니다. 예: `workflow__workflow_mission_list`. 저장된 구성은 증거가 아닙니다; 반환된 도구 결과가 증거입니다. `prompts/first-test.md`를 보세요.

## 모든 어댑터와 함께 여행하는 규칙

- 생산자는 자기 작업을 결코 승인하지 않습니다; 다른 검증자가 완성합니다.
- 숫자와 용량은 출처가 있을 때만, 또는 `[por verificar]`로 표시합니다.
- 소유자의 말 없이는 아무것도 공개되지 않습니다.
- 워크스페이스나 구성에 비밀, 개인 사례, 고객 데이터가 없습니다.

## 검증

```bash
python3 tools/validate_adapters.py
python3 -m unittest discover -s tests
```

검증기는 모든 JSON 스니펫을 파싱하고, 비밀처럼 보이는 값과 실제처럼 보이는 개인 엔드포인트를 거부하며, 문서화된 도구 목록이 이 어댑터들로 커버되는 companion 도구를 포함하는지 확인합니다. 의존성 0.

스페인어 가이드: [README.md](README.md). MIT 라이선스.

## 여기서 시작하기

1. 먼저 companion README를 읽으세요: https://github.com/iglm/gembridge-companion
2. `adapters/` 아래에서 당신의 클라이언트를 고르고, 그 구성을 복사하고, 엔드포인트 자리표시자만 당신 자신의 GemBridge URL로 바꾸세요.
3. 클라이언트에서 도구를 나열한 뒤, 어떤 미션보다 먼저 무해한 읽기 호출을 하세요.

구성만: 이 저장소에는 비밀, 토큰, 개인 엔드포인트가 없습니다. 실제 페어링 코드나 자격 증명을 여기에 결코 커밋하지 마세요.

## 유지 관리 상태(2026-12-10)

- 열한 개 클라이언트 어댑터가 문서화되어 있습니다; 클라이언트 UI와 요금제 한도는 자주 바뀌므로 각 어댑터는 당신의 버전에서 검증하라는 메모를 유지합니다.
- 편집할 때마다 검증: `python3 tools/validate_adapters.py`와 `python3 -m unittest discover -s tests`.
- companion 도구 개수는 companion README에 있으며, 오래된 숫자를 피하려고 여기에 복제하지 않습니다.

## 🔀 워크플로

이 세 다이어그램은 MCP 클라이언트가 어떻게 연결되는지, 어댑터가 어떻게 단계별로 설치되는지, 구성이 정말 작동하는지 어떻게 검증하는지를 보여줍니다. 저장소에 비밀은 없습니다.

### 1. 아키텍처

클라이언트 간에 바뀌는 것은 구성 파일, 그 주 키, 필드 이름입니다; 목적지는 같습니다: `stdio`를 통한 로컬 companion 또는 OAuth가 있는 HTTPS를 통한 원격 GemBridge 엔드포인트.

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 adapters 안의 클라이언트별 어댑터"]
  B["🖱️ Cursor와 VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode, Hermes, 웹 클라이언트"] --> E
  E --> F["💻 로컬 stdio 경로: 같은 기계의 companion"]
  E --> G["🌐 OAuth와 당신 자신의 호스트를 통한 원격 HTTPS 경로"]
  F --> H["🧩 companion 도구"]
  G --> H
  H --> I["📋 검증과 증거가 있는 미션"]
```

### 2. 워크플로와 단계별 사용

```mermaid
flowchart TD
  A["1. 먼저 companion README 읽기"] --> B["2. adapters 폴더에서 당신의 클라이언트 고르기"]
  B --> C{"로컬 경로인가 원격 경로인가?"}
  C -->|로컬| D["3. companion 설치하고 stdio 스니펫 복사하기"]
  C -->|원격| E["3. 스니펫 복사하고 호스트 자리표시자만 바꾸기"]
  D --> F["4. 클라이언트에서 도구 나열하기"]
  E --> F
  F --> G["5. 무해한 읽기 호출 하기"]
  G --> H{"실제 결과가 돌아왔는가?"}
  H -->|아니오| X["↩️ 파일, 주 키, 클라이언트 버전 확인하기"]
  X --> B
  H -->|예| I["✅ 미션 작업 시작하기"]
```

### 3. 검증과 품질

저장된 구성은 증거가 아닙니다: 증거는 녹색 검증기, 통과하는 테스트, 클라이언트에서의 첫 실제 호출입니다.

```mermaid
flowchart TD
  A["📥 새 어댑터 또는 편집된 어댑터"] --> B["🧪 tools/validate_adapters.py 실행하기"]
  B --> C{"유효한 JSON이며 비밀·개인 엔드포인트가 없는가?"}
  C -->|아니오| X["⛔ 스니펫 고치기, 실제 토큰을 결코 붙여넣지 않기"]
  X --> B
  C -->|예| D["🧪 unittest로 테스트 실행하기"]
  D --> E{"companion 도구 커버리지가 유지되는가?"}
  E -->|아니오| X
  E -->|예| F["🔎 당신의 클라이언트 버전에서 첫 테스트"]
  F --> G{"도구를 나열하고 읽기에 응답하는가?"}
  G -->|아니오| Y["↩️ 조정하고 당신의 버전에서 검증 메모 남기기"]
  Y --> B
  G -->|예| H["✅ 증거로 검증된 어댑터"]
```

---

*마무리(2026-12-13 개정): 활성 상태이며 집에서 유지 관리합니다. 사용법: 여기서 시작하기와 검증을 따르세요; 각 어댑터는 MCP 클라이언트에 연결하기 전에 테스트됩니다. 이 README에는 키, 토큰, 비공개 데이터가 없습니다; 비밀은 저장소 밖, 안전한 보관함에 삽니다. 저자: Lucas Mateo Tabares Franco.*

## 스페인어 가이드(농장 비유)

저자: Lucas Mateo Tabares Franco.

농장을 상상하세요: 챕터 창고는 같고, GemBridge 포크는 임시 열쇠가 있는 문이며, companion은 수첩과 companion의 현행 도구를 가진 집사입니다(그 README 참조). 플랫폼을 바꾸는 것 —Gemini, Claude, Cursor, VS Code, OpenCode, Kimi, Raquel— 은 일꾼이나 방문 농학자를 바꾸는 것이지 창고나 집사를 바꾸는 것이 아닙니다.

그래서 플랫폼마다 저장소를 만들지 않았습니다: MCP가 이미 공통 플러그이고 거의 어떤 플랫폼도 어댑터 코드를 필요로 하지 않으며 다른 구성 쪽지 하나만 필요합니다. 이 저장소는 그 쪽지들을 클라이언트마다 하나씩, 검증되고 비밀 없이 보관해 companion 핵심이 깨끗하고 의존성 없게 유지됩니다. 결정의 상세는 `DECISION.md`에 있습니다.

들어가는 두 방법: 로컬에서는 클라이언트가 같은 기계에서 `gembridge-companion`을 시작합니다; 원격에서는 클라이언트가 OAuth가 있는 HTTPS 문으로 당신 자신의 GemBridge에 들어가며 `YOUR-GEMBRIDGE-HOST`를 당신 주소로 바꿉니다. 키, 페어링 코드, 공개하고 싶지 않은 개인 주소를 결코 커밋하지 마세요.

항상 첫 테스트: 도구 나열과 무해한 읽기 호출 한 번. 구성 파일이 있다는 것은 아무것도 증명하지 않습니다; 증명은 도구가 응답하는 것입니다. 모든 플랫폼의 집 규칙: 생산자는 자기를 승인하지 않고, 숫자는 출처가 있거나 검증 표시가 있을 때만, 소유자의 말 없이는 아무것도 공개되지 않으며, 창고에 비밀이나 개인 사례가 없습니다. MIT 라이선스.

<!-- donaciones-lucas-mateo -->
## 이 프로젝트 후원하기

이 프로젝트는 그 라이선스 아래 무료이며 오픈 소스이고, 앞으로도 그럴 것입니다. 유용하다고 느끼고 Lucas Mateo Tabares Franco의 일을 후원하고 싶다면 자발적으로 기부할 수 있습니다. 기부는 사용의 요건이 아니며, 기능이나 지원을 사지 않고, 라이선스를 바꾸지 않습니다.

- **Binance Pay ID(Binance UID):** `73300140`

<details>
<summary>암호화폐 기부</summary>

- **USDT(BEP20 / BNB Smart Chain 네트워크):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC(Bitcoin 네트워크):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX(Tron / TRC20 네트워크; 최소 입금 >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

각 자산에 표시된 네트워크만 사용하세요; 다른 네트워크로 보내면 자금을 잃을 수 있습니다.
</details>
