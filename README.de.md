<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="gembridge-adapters — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml/badge.svg)](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/gembridge-adapters) [![Last commit](https://img.shields.io/github/last-commit/iglm/gembridge-adapters?style=flat-square&color=f59e0b)](https://github.com/iglm/gembridge-adapters/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Deutsch</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Profil von Lucas Mateo Tabares Franco</a></p>

# gembridge-adapters

Konfigurations-Adapter, um gembridge-companion und einen entfernten GemBridge-Endpunkt aus verschiedenen MCP-Clients zu nutzen, ohne Code zu duplizieren: Was sich zwischen Clients ändert, ist die Datei, ihr Hauptschlüssel und die Feldnamen.

**Basis, Beitrag und Umfang:** Die Basis ist GemBridge (Werk von mingzi206-gh, MIT) und sein Companion des Hauses; der Beitrag dieses Repos sind nur die Konfigurations-Adapter je MCP-Client, validiert ohne echte Token. Kein Adapter berührt Produktion oder speichert Zugangsdaten: Jeder legt seinen eigenen Endpunkt und Schlüssel außerhalb des Repos ab.

## Architektur auf einen Blick

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 Validierte Konfiguration"]
  B["🖱️ Cursor / VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode / Hermes"] --> E
  E --> F["🧩 Lokaler Companion"]
  E --> G["🌐 Entfernter OAuth-Endpunkt"]
```

## Was enthalten ist

| Weg | Wann |
|---|---|
| Lokal `stdio` | Der Client startet den Companion auf derselben Maschine |
| Entfernt HTTPS + OAuth | Der Client verbindet sich mit Ihrem GemBridge-Endpunkt |
| Validierung | Versionierte, getestete Snippets, ohne echte Token |

## Zwei Wege hinein

1. **Lokal (stdio):** Der Client startet `gembridge-companion` auf derselben Maschine. Installieren Sie ihn zuerst aus dem Companion-Repo und kopieren Sie dann das lokale Snippet für Ihren Client.
2. **Entfernt (HTTPS + OAuth):** Der Client verbindet sich mit Ihrem GemBridge-Endpunkt. Ersetzen Sie `YOUR-GEMBRIDGE-HOST` durch Ihren eigenen Host. Committen Sie nie ein echtes Token, einen Pairing-Code oder einen persönlichen Endpunkt, den Sie nicht öffentlich wollen.

## Adapter

| Client | Lokal stdio | Entfernt HTTPS | Ordner |
|---|---|---|---|
| Claude Code | `.mcp.json` | `.mcp.json` (type http) | `adapters/claude-code/` |
| Cursor | `.cursor/mcp.json` | dieselbe Datei, `url` | `adapters/cursor/` |
| VS Code / Copilot | `.vscode/mcp.json` (`servers`) | dieselbe Datei, type http | `adapters/vscode/` |
| OpenCode | `opencode.json` (`mcp.servers`) | dieselbe Datei, type remote | `adapters/opencode/` |
| Gemini CLI | `.gemini/settings.json` | dieselbe Datei, `httpUrl` | `adapters/gemini-cli/` |
| Kimi Code | `mcp.json` [in Ihrer Version prüfen] | dieselbe Datei, `url` | `adapters/kimi-code/` |
| Windsurf / Devin | `mcp_config.json` | dieselbe Datei, `serverUrl` | `adapters/windsurf/` |
| Hermes Agent | `config.yaml`-Snippet | dasselbe Snippet, url | `adapters/hermes/` |
| Claude web | — | benutzerdefinierter Connector per URL | `adapters/claude-web/` |
| Gemini web | — | benutzerdefinierter Connector per URL | `adapters/gemini-web/` |
| ChatGPT | — | benutzerdefinierte MCP-App [Plan prüfen] | `adapters/chatgpt/` |

## Erster Test, immer

Welcher Client auch immer: zuerst die Werkzeuge auflisten, dann einen harmlosen Leseaufruf machen (zum Beispiel `workflow_mission_templates` oder `workflow_mission_list`). Durch einen GemBridge-Hub erscheinen die Companion-Werkzeuge mit Präfix, z. B. `workflow__workflow_mission_list`. Eine gespeicherte Konfiguration ist kein Beweis; ein zurückgegebenes Werkzeugergebnis ist es. Siehe `prompts/first-test.md`.

## Regeln, die mit jedem Adapter reisen

- Der Produzent genehmigt nie seine eigene Arbeit; ein anderer Verifizierer vervollständigt.
- Zahlen und Dosen nur mit Quelle oder markiert `[por verificar]`.
- Nichts wird ohne das Wort des Eigentümers veröffentlicht.
- Keine Geheimnisse, persönlichen Fälle oder Kundendaten im Workspace oder in Konfigurationen.

## Validieren

```bash
python3 tools/validate_adapters.py
python3 -m unittest discover -s tests
```

Der Validator parst jedes JSON-Snippet, lehnt geheimnisähnliche Werte und echt aussehende persönliche Endpunkte ab und prüft, dass die dokumentierte Werkzeugliste die von diesen Adaptern abgedeckten Companion-Werkzeuge enthält. Null Abhängigkeiten.

Spanischer Leitfaden: [README.md](README.md). MIT-Lizenz.

## Hier anfangen

1. Zuerst das Companion-README lesen: https://github.com/iglm/gembridge-companion
2. Ihren Client unter `adapters/` wählen, seine Konfiguration kopieren und nur den Endpunkt-Platzhalter durch Ihre eigene GemBridge-URL ersetzen.
3. Die Werkzeuge aus dem Client auflisten, dann vor jeder Mission einen harmlosen Leseaufruf machen.

Nur Konfiguration: Dieses Repository enthält keine Geheimnisse, Token oder persönlichen Endpunkte. Committen Sie hier nie einen echten Pairing-Code oder Zugangsdaten.

## Wartungszustand (2026-12-10)

- Elf Client-Adapter sind dokumentiert; Client-Oberfläche und Planlimits ändern sich oft, also behält jeder Adapter seine Notiz, in Ihrer Version zu prüfen.
- Nach jeder Änderung validieren: `python3 tools/validate_adapters.py` und `python3 -m unittest discover -s tests`.
- Die Werkzeugzählungen des Companions leben im Companion-README, hier nicht dupliziert, um veraltete Zahlen zu vermeiden.

## 🔀 Arbeitsabläufe

Diese drei Diagramme zeigen, wie sich MCP-Clients verbinden, wie ein Adapter schrittweise installiert wird und wie geprüft wird, dass eine Konfiguration wirklich funktioniert, ohne Geheimnisse im Repository.

### 1. Architektur

Was sich zwischen Clients ändert, ist die Konfigurationsdatei, ihr Hauptschlüssel und die Feldnamen; das Ziel ist dasselbe: der lokale Companion über `stdio` oder der entfernte GemBridge-Endpunkt über HTTPS mit OAuth.

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 Adapter je Client in adapters"]
  B["🖱️ Cursor und VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode, Hermes und Web-Clients"] --> E
  E --> F["💻 Lokaler stdio-Weg: Companion auf derselben Maschine"]
  E --> G["🌐 Entfernter HTTPS-Weg mit OAuth und Ihrem eigenen Host"]
  F --> H["🧩 Companion-Werkzeuge"]
  G --> H
  H --> I["📋 Missionen mit Verifikation und Belegen"]
```

### 2. Arbeitsablauf und schrittweise Nutzung

```mermaid
flowchart TD
  A["1. Zuerst das Companion-README lesen"] --> B["2. Ihren Client im Ordner adapters wählen"]
  B --> C{"Lokaler oder entfernter Weg?"}
  C -->|Lokal| D["3. Companion installieren und stdio-Snippet kopieren"]
  C -->|Entfernt| E["3. Snippet kopieren und nur den Host-Platzhalter ersetzen"]
  D --> F["4. Werkzeuge aus dem Client auflisten"]
  E --> F
  F --> G["5. Einen harmlosen Leseaufruf machen"]
  G --> H{"Kam ein echtes Ergebnis zurück?"}
  H -->|Nein| X["↩️ Datei, Hauptschlüssel und Client-Version prüfen"]
  X --> B
  H -->|Ja| I["✅ Missionen zu arbeiten beginnen"]
```

### 3. Verifikation und Qualität

Eine gespeicherte Konfiguration ist kein Beweis: Der Beleg ist der grüne Validator, die bestandenen Tests und ein erster echter Aufruf aus dem Client.

```mermaid
flowchart TD
  A["📥 Neuer oder geänderter Adapter"] --> B["🧪 tools/validate_adapters.py ausführen"]
  B --> C{"Gültiges JSON, keine Geheimnisse oder persönlichen Endpunkte?"}
  C -->|Nein| X["⛔ Snippet korrigieren, nie ein echtes Token einfügen"]
  X --> B
  C -->|Ja| D["🧪 Tests mit unittest ausführen"]
  D --> E{"Bleibt die Abdeckung der Companion-Werkzeuge erhalten?"}
  E -->|Nein| X
  E -->|Ja| F["🔎 Erster Test in Ihrer Client-Version"]
  F --> G{"Listet er Werkzeuge und antwortet auf das Lesen?"}
  G -->|Nein| Y["↩️ Anpassen und die Notiz zum Prüfen in Ihrer Version lassen"]
  Y --> B
  G -->|Ja| H["✅ Adapter mit Belegen verifiziert"]
```

---

*Abschluss (Revision 2026-12-13): aktiv und vom Haus gepflegt. Nutzung: Hier anfangen und Validieren folgen; jeder Adapter wird getestet, bevor er an einen MCP-Client angeschlossen wird. Keine Schlüssel, Token oder privaten Daten in diesem README; Geheimnisse leben außerhalb des Repositorys im sicheren Tresor. Autor: Lucas Mateo Tabares Franco.*

## Spanischer Leitfaden (Hof-Metapher)

Autor: Lucas Mateo Tabares Franco.

Stellen Sie sich den Hof vor: Das Kapitel-Lager ist dasselbe, der GemBridge-Fork ist die Tür mit zeitweiligem Schlüssel und der Companion ist der Verwalter mit Notizbuch und den geltenden Werkzeugen des Companions (siehe sein README). Die Plattform zu wechseln —Gemini, Claude, Cursor, VS Code, OpenCode, Kimi, Raquel— heißt, den Arbeiter oder den besuchenden Agronomen zu wechseln, nicht das Lager oder den Verwalter.

Darum wurde kein Repository je Plattform gemacht: MCP ist schon der gemeinsame Stecker und fast keine Plattform braucht Adapter-Code, nur ein anderes Konfigurationszettelchen. Dieses Repository bewahrt diese Zettelchen, eines je Client, validiert und ohne Geheimnisse, damit der Kern des Companions sauber und abhängigkeitsfrei bleibt. Das Detail der Entscheidung steht in `DECISION.md`.

Zwei Wege hinein: lokal startet der Client `gembridge-companion` auf derselben Maschine; entfernt tritt der Client durch die HTTPS-Tür mit OAuth zu Ihrem eigenen GemBridge ein und ersetzt `YOUR-GEMBRIDGE-HOST` durch Ihre Adresse. Committen Sie nie einen Schlüssel, einen Pairing-Code oder eine persönliche Adresse, die Sie nicht öffentlich wollen.

Erster Test immer: Werkzeuge auflisten und ein harmloser Leseaufruf. Dass die Konfigurationsdatei existiert, beweist nichts; der Beweis ist, dass das Werkzeug antwortet. Hausregeln auf allen Plattformen: Wer produziert, genehmigt sich nicht selbst, Zahlen nur mit Quelle oder als zu prüfen markiert, nichts wird ohne das Wort des Eigentümers veröffentlicht und kein Geheimnis oder persönlicher Fall im Lager. MIT-Lizenz.

<!-- donaciones-lucas-mateo -->
## Dieses Projekt unterstützen

Dieses Projekt ist unter seiner Lizenz kostenlos und Open Source und wird es bleiben. Wenn Sie es nützlich finden und die Arbeit von Lucas Mateo Tabares Franco unterstützen möchten, können Sie freiwillig spenden. Spenden ist keine Voraussetzung für die Nutzung, kauft keine Funktionen oder Unterstützung und ändert die Lizenz nicht.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Spende in Kryptowährungen</summary>

- **USDT (Netzwerk BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin-Netzwerk):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron- / TRC20-Netzwerk; Mindesteinzahlung >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Verwenden Sie nur das für jeden Vermögenswert angezeigte Netzwerk; Senden über ein anderes Netzwerk kann zum Verlust der Mittel führen.
</details>
