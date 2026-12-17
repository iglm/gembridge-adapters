<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="gembridge-adapters — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml/badge.svg)](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/gembridge-adapters) [![Last commit](https://img.shields.io/github/last-commit/iglm/gembridge-adapters?style=flat-square&color=f59e0b)](https://github.com/iglm/gembridge-adapters/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Français</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Profil de Lucas Mateo Tabares Franco</a></p>

# gembridge-adapters

Adaptateurs de configuration pour utiliser gembridge-companion et un endpoint GemBridge distant depuis différents clients MCP, sans dupliquer de code : ce qui change entre clients, c'est le fichier, sa clé principale et les noms de champs.

**Base, apport et portée :** la base est GemBridge (œuvre de mingzi206-gh, MIT) et son companion de la maison ; l'apport de ce dépôt, ce sont seulement les adaptateurs de configuration par client MCP, validés sans jetons réels. Aucun adaptateur ne touche la production ni ne garde d'identifiants : chacun met son propre endpoint et sa clé hors du dépôt.

## Architecture en un coup d'œil

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 Configuration validée"]
  B["🖱️ Cursor / VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode / Hermes"] --> E
  E --> F["🧩 Companion local"]
  E --> G["🌐 Endpoint distant OAuth"]
```

## Ce qui est inclus

| Voie | Quand |
|---|---|
| Locale `stdio` | Le client démarre le companion sur la même machine |
| Distante HTTPS + OAuth | Le client se connecte à votre endpoint GemBridge |
| Validation | Snippets versionnés et testés, sans jetons réels |

## Deux façons d'entrer

1. **Locale (stdio) :** le client démarre `gembridge-companion` sur la même machine. Installez-le d'abord depuis le dépôt du companion, puis copiez le snippet local pour votre client.
2. **Distante (HTTPS + OAuth) :** le client se connecte à votre endpoint GemBridge. Remplacez `YOUR-GEMBRIDGE-HOST` par votre propre hôte. Ne commitez jamais un jeton réel, un code d'appairage ni un endpoint personnel que vous ne voulez pas public.

## Adaptateurs

| Client | Local stdio | Distant HTTPS | Dossier |
|---|---|---|---|
| Claude Code | `.mcp.json` | `.mcp.json` (type http) | `adapters/claude-code/` |
| Cursor | `.cursor/mcp.json` | même fichier, `url` | `adapters/cursor/` |
| VS Code / Copilot | `.vscode/mcp.json` (`servers`) | même fichier, type http | `adapters/vscode/` |
| OpenCode | `opencode.json` (`mcp.servers`) | même fichier, type remote | `adapters/opencode/` |
| Gemini CLI | `.gemini/settings.json` | même fichier, `httpUrl` | `adapters/gemini-cli/` |
| Kimi Code | `mcp.json` [vérifiez dans votre version] | même fichier, `url` | `adapters/kimi-code/` |
| Windsurf / Devin | `mcp_config.json` | même fichier, `serverUrl` | `adapters/windsurf/` |
| Hermes Agent | snippet `config.yaml` | même snippet, url | `adapters/hermes/` |
| Claude web | — | connecteur personnalisé par URL | `adapters/claude-web/` |
| Gemini web | — | connecteur personnalisé par URL | `adapters/gemini-web/` |
| ChatGPT | — | app MCP personnalisée [vérifiez le plan] | `adapters/chatgpt/` |

## Premier test, toujours

Quel que soit le client : listez d'abord les outils, puis faites un appel de lecture inoffensif (par exemple `workflow_mission_templates` ou `workflow_mission_list`). À travers un hub GemBridge, les outils du companion apparaissent préfixés, p. ex. `workflow__workflow_mission_list`. Une configuration enregistrée n'est pas une preuve ; un résultat d'outil renvoyé l'est. Voir `prompts/first-test.md`.

## Règles qui voyagent avec chaque adaptateur

- Le producteur n'approuve jamais son propre travail ; un vérificateur distinct complète.
- Chiffres et doses seulement avec une source, ou marqués `[por verificar]`.
- Rien n'est publié sans la parole du propriétaire.
- Aucun secret, cas personnel ni donnée de client dans le workspace ni dans les configurations.

## Valider

```bash
python3 tools/validate_adapters.py
python3 -m unittest discover -s tests
```

Le validateur analyse chaque snippet JSON, rejette les valeurs ayant l'apparence d'un secret et les endpoints personnels ayant l'apparence du réel, et vérifie que la liste documentée d'outils couvre les outils du companion pris en charge par ces adaptateurs. Zéro dépendance.

Guide en espagnol : [README.md](README.md). Licence MIT.

## Commencez ici

1. Lisez d'abord le README du companion : https://github.com/iglm/gembridge-companion
2. Choisissez votre client sous `adapters/`, copiez sa configuration et remplacez seulement le marqueur d'endpoint par votre propre URL GemBridge.
3. Listez les outils depuis le client, puis faites un appel de lecture inoffensif avant toute mission.

Configuration seulement : ce dépôt ne contient ni secrets, ni jetons, ni endpoints personnels. Ne commitez jamais ici un code d'appairage ni un identifiant réel.

## État de maintenance (2026-12-10)

- Onze adaptateurs de client sont documentés ; l'interface du client et les limites de plan changent souvent, donc chaque adaptateur garde sa note de vérification dans votre version.
- Validez après chaque modification : `python3 tools/validate_adapters.py` et `python3 -m unittest discover -s tests`.
- Les comptes d'outils du companion vivent dans le README du companion, non dupliqués ici, pour éviter les chiffres périmés.

## 🔀 Flux de travail

Ces trois diagrammes montrent comment les clients MCP se connectent, comment un adaptateur s'installe pas à pas et comment on vérifie qu'une configuration fonctionne vraiment, sans secrets dans le dépôt.

### 1. Architecture

Ce qui change entre clients, c'est le fichier de configuration, sa clé principale et les noms de champs ; la destination est la même : le companion local par `stdio` ou l'endpoint GemBridge distant par HTTPS avec OAuth.

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 Adaptateur par client dans adapters"]
  B["🖱️ Cursor et VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode, Hermes et clients web"] --> E
  E --> F["💻 Voie locale stdio : companion sur la même machine"]
  E --> G["🌐 Voie distante HTTPS avec OAuth et votre propre hôte"]
  F --> H["🧩 Outils du companion"]
  G --> H
  H --> I["📋 Missions avec vérification et preuves"]
```

### 2. Flux de travail et usage pas à pas

```mermaid
flowchart TD
  A["1. Lire d'abord le README du companion"] --> B["2. Choisir votre client dans le dossier adapters"]
  B --> C{"Voie locale ou distante ?"}
  C -->|Locale| D["3. Installer le companion et copier le snippet stdio"]
  C -->|Distante| E["3. Copier le snippet et remplacer seulement le marqueur d'hôte"]
  D --> F["4. Lister les outils depuis le client"]
  E --> F
  F --> G["5. Faire un appel de lecture inoffensif"]
  G --> H{"Un résultat réel est-il revenu ?"}
  H -->|Non| X["↩️ Vérifier fichier, clé principale et version du client"]
  X --> B
  H -->|Oui| I["✅ Commencer à travailler les missions"]
```

### 3. Vérification et qualité

Une configuration enregistrée n'est pas une preuve : l'évidence, c'est le validateur au vert, les tests qui passent et un premier appel réel depuis le client.

```mermaid
flowchart TD
  A["📥 Adaptateur nouveau ou modifié"] --> B["🧪 Exécuter tools/validate_adapters.py"]
  B --> C{"JSON valide, sans secrets ni endpoints personnels ?"}
  C -->|Non| X["⛔ Corriger le snippet, ne jamais coller un jeton réel"]
  X --> B
  C -->|Oui| D["🧪 Exécuter les tests avec unittest"]
  D --> E{"La couverture des outils du companion est-elle maintenue ?"}
  E -->|Non| X
  E -->|Oui| F["🔎 Premier test dans votre version du client"]
  F --> G{"Liste-t-il les outils et répond-il à la lecture ?"}
  G -->|Non| Y["↩️ Ajuster et laisser la note de vérification dans votre version"]
  Y --> B
  G -->|Oui| H["✅ Adaptateur vérifié avec preuves"]
```

---

*Clôture (révision 2026-12-13) : actif et maintenu par la maison. Usage : suivre Commencez ici et Valider ; chaque adaptateur est testé avant d'être connecté à un client MCP. Aucune clé, aucun jeton ni donnée privée dans ce README ; les secrets vivent hors du dépôt, dans le coffre sécurisé. Auteur : Lucas Mateo Tabares Franco.*

## Guide en espagnol (métaphore de la ferme)

Auteur : Lucas Mateo Tabares Franco.

Imaginez la ferme : le magasin de chapitres est le même, le fork GemBridge est la porte à clé temporaire et le companion est le majordome avec carnet et les outils en vigueur du companion (voir son README). Changer de plateforme —Gemini, Claude, Cursor, VS Code, OpenCode, Kimi, Raquel— c'est changer de travailleur ou d'agronome visiteur, pas changer de magasin ni de majordome.

C'est pourquoi on n'a pas fait un dépôt par plateforme : MCP est déjà la prise commune et presque aucune plateforme n'a besoin de code adaptateur, seulement d'un petit papier de configuration différent. Ce dépôt garde ces petits papiers, un par client, validés et sans secrets, pour que le noyau du companion reste propre et sans dépendances. Le détail de la décision est dans `DECISION.md`.

Deux façons d'entrer : en local, le client démarre `gembridge-companion` sur la même machine ; en distant, le client entre par la porte HTTPS avec OAuth vers votre propre GemBridge, en remplaçant `YOUR-GEMBRIDGE-HOST` par votre adresse. Ne commitez jamais une clé, un code d'appairage ni une adresse personnelle que vous ne voulez pas publique.

Premier test toujours : lister les outils et un appel de lecture inoffensif. Que le fichier de configuration existe ne prouve rien ; la preuve est que l'outil réponde. Règles de la maison sur toutes les plateformes : le producteur ne s'approuve pas, chiffres seulement avec source ou marqués à vérifier, rien n'est publié sans la parole du propriétaire et aucun secret ni cas personnel dans le magasin. Licence MIT.

<!-- donaciones-lucas-mateo -->
## Soutenir ce projet

Ce projet est gratuit et open source sous sa licence, et il le restera. Si vous le trouvez utile et souhaitez soutenir le travail de Lucas Mateo Tabares Franco, vous pouvez faire un don volontaire. Donner n'est pas requis pour l'utiliser, n'achète ni fonctions ni support et ne change pas la licence.

- **ID Binance Pay (UID Binance) :** `73300140`

<details>
<summary>Don en cryptomonnaies</summary>

- **USDT (réseau BEP20 / BNB Smart Chain) :** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (réseau Bitcoin) :** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (réseau Tron / TRC20 ; dépôt minimum >0.99 TRX) :** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Utilisez uniquement le réseau indiqué pour chaque actif ; envoyer sur un autre réseau peut entraîner la perte des fonds.
</details>
