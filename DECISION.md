# Decision: one adapters repo, not one repo per platform

Date: 2026-12-09. Author: Lucas Mateo Tabares Franco.
Authorization: Lucas said on 2026-12-09 that if other platforms need other
repos, they should be made. This document records the evaluation of which
ones actually do.

## Criterion

A separate code repo is justified only when a platform needs executable
adapter code that cannot be expressed as MCP configuration: a UI component,
an editor extension, a plugin with its own lifecycle, or a protocol
translation. If the platform already speaks MCP over stdio or Streamable
HTTP + OAuth, an "adapter repo" would only duplicate configuration and drift
out of sync with the companion.

## Evaluation

| Platform | Speaks MCP | Needs code today | Verdict |
|---|---|---|---|
| Gemini web | remote HTTPS + OAuth, proven in house | no | config/instructions only |
| Claude web | remote custom connector, docs verified, account [por verificar] | no | instructions only |
| Claude Code | stdio + HTTP | no | config snippet |
| ChatGPT | custom MCP app, plan/role [por verificar] | only if an in-chat UI is wanted later | instructions only for now; revisit if Apps SDK UI is ordered |
| Cursor | stdio + HTTP/SSE | no | config snippet |
| VS Code / Copilot | stdio + HTTP, `servers` key | only if a marketplace extension is wanted later | config snippet; extension repo not justified yet |
| Windsurf / Devin | stdio + HTTP/SSE | no | config snippet |
| OpenCode | local + remote, `mcp.servers` in v2 | no | config snippet, both shapes labelled |
| Gemini CLI | stdio + HTTP (`httpUrl`) | no | config snippet |
| Kimi Code | stdio + HTTP [verify installed version] | no | config snippet |
| Hermes Agent | native MCP client, stdio + HTTP | no; a skill can ride in this repo | config + skill note |
| JCode | [por verificar] in installed version | unknown | no repo until verified; stdio companion is the safe route |

## Result

One public MIT repo, `iglm/gembridge-adapters`, holding per-client config
snippets, first-test prompts, and a zero-dependency validator that rejects
secret-looking values and checks the 20-tool list. The companion core stays
clean; config churn lands here. Future separate repos remain possible, with
evidence, for: a VS Code marketplace extension, a ChatGPT Apps SDK UI, or a
Hermes plugin with real lifecycle code. None is created speculatively today:
an empty repo per platform would be eleven more fences to maintain and no
extra cattle.

No account was connected and nothing was sent to the GemBridge upstream
owner in making this repo; upstream contributions are paused by Lucas's
order of 2026-12-09.
