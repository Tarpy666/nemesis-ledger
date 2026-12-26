# Competitor Capability Matrix

Scope: `/root/.opencode` factory (OpenCode/Cline/Aider/OpenHands/SWE-agent/Continue/Codex-CLI reference set).  
Generated: 2026-12-13. Source of truth (machine): `session_audit/competitors/CAPABILITY_MATRIX.json`.

Legend: `integrate` = we have an equivalent and should wire/use it; `adapt` = partial equivalent, needs adapter/policy mapping; `gap` = no real equivalent, integrate via plugin/adapter.

| Capability | OpenCode | Cline | Aider | OpenHands | SWE-agent | Continue | Codex-CLI | Our equivalent (this repo) | Status |
|---|---|---|---|---|---|---|---|---|---|
| MCP tools/servers | native MCP client config | native MCP host | no (CLI) | tooling/runtime plugins | no native MCP | MCP context providers | MCP client | `session_audit/competitors/PLUGIN_REGISTRY.json` (mcp adapter), `lib/competitors.py`, opencode config surface | adapt |
| ACP / agent control | native ACP/agent server | editor agent protocol | no | agent-server/SDK API | CLI agent loop | IDE agent | agent CLI | `bin/factory` -> `bin/prompter`/`lib/prompter.py` (`ensure_session`,`inject_once`,`switch_model`) driving opencode HTTP session API; system/alt opencode binaries | integrate |
| Hooks / lifecycle gates | plugins/hooks | hooks/workflows | lint/test hooks | runtime callbacks | repro/command hooks | rules/hooks | approvals/policy hooks | `lib/ticket.py` (dock/exit/verify), `lib/ticket_deliver.py` (read-back delivery), `lib/taskguard.py`, `lib/wo.py` dispatch/review gate, `lib/ideac_deploy.py` | integrate |
| Plugins/extensions | plugins + npm | VSCode extension | scripts | plugins/SDK | configurable tools | plugins/extensions | extensions/skills | `lib/starfactory.plugin.js`, `session_audit/competitors/PLUGIN_REGISTRY.json`, `lib/competitors.py`, `bin/capmatrix` | integrate |
| Skills / instructions | SKILL.md skills | rules/workflows | conventions | microagents/skills | config/prompts | rules | skills | `.opencode/skills/auto-worker/SKILL.md`, `.claude/skills/autonomous-execution/SKILL.md`, opencode `skill` tool | integrate |
| Subagents / roles | builder/subagents | multi-step agent | architect/editor | multi-agent | main loop | agent modes | review/multi-agent | `lib/prompter.py` (AGENT=builder), `bin/autoworker` persistent worker, `lib/wo.py` run/review prompts, `bin/factory` dispatch/verify | integrate |
| Tool approval / policy | permission rules | human approval | confirm/auto | confirm+sandbox | command constraints | allow/deny | sandbox/approvals | `lib/taskguard.py` (build-only admit), `lib/router.py` (slot/cooldown policy), `bin/admit`, AGENTS rules; per-adapter allowlist in registry | adapt |
| Sandbox / workspace isolation | workdir+perms | workspace | repo/git | container sandbox | container env | workspace | sandbox modes | workdir scoping, WO `constraints/recoverability`, ticket scope hash; no hard container runner (use cli/http adapters) | gap |
| Trajectories / evidence | session history | task transcript | git diffs | trajectories/events | trajectories | logs | transcripts | `lib/ticket.py` evidence_hash+artifact checks, `session_audit/tickets/dock_ledger.jsonl`, `lib/ticket_deliver.py` read-back proof, `bin/receiptctl`, `bin/truth` DB-grounded, factory/route ledgers | integrate |
| Session resume / continuity | session resume | task resume | chat history | runtime state | run state | session history | resume/threads | `lib/prompter.py ensure_session/switch_model`, `bin/autoworker` state (`session_audit/router/autoworker_state.json`), `bin/cycle24`, opencode session DB | integrate |
| CLI / IDE / Web / SDK | CLI+TUI+web+IDE | IDE | CLI | web+SDK+CLI | CLI | IDE+CLI | CLI+IDE | `bin/factory`,`bin/route`,`bin/admit`,`bin/receiptctl`,`bin/capmatrix`,`bin/autoworker`,`bin/truth`,`lib/factory_api.py`,`lib/sdk.py`, opencode web `:18924/:9667` | integrate |
| Widgets / UI components | web UI | IDE panels | terminal | web UI | none | IDE panels | app/IDE | `:18923` codex-web reddot (separate, real); no factory-owned widget; AGENTS forbids fake HTML injection | gap |

## Integration stance
- **Integrate now (native):** opencode ACP/session API, ticket/receipt conveyor, taskguard admission, router slots, autoworker/cycle24, truth DB evidence.
- **Adapt via registry:** MCP/ACP/hook/policy surfaces exposed by competitors mapped to `PLUGIN_REGISTRY.json` adapters with evidence hooks.
- **Gap (declare, don't fake):** hard container sandbox and factory-owned widgets; fill by running sandboxed cli/http adapters and only real served UI.
