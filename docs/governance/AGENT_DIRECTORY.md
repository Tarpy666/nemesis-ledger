# Agent Directory — who executes what, where documents live

Generated: 2027-01-02T15:24:57Z | Circuit: **half_open** | Pass-rate: 0.96

## Authority chain
worker_agent -> CEO portfolio (CEO-1..5) -> Oligarchy 8/40 (quorum 5, supermajority 6) -> MAIN CEO control aperture (master) -> operator

## CEOs / syndicates (load from registries)
- **CEO-1 CORE** — factory conveyor/tickets/receipts | alloc compute 25% mem 25% | artifacts: lib/wo.py, bin/ticket, bin/receiptctl, session_audit/factory_ledger.jsonl
- **CEO-2 CLI FLEET** — keyless shims, circuit breaker slots, cli-audit rebuilds | alloc compute 20% mem 20% | artifacts: session_audit/router/slots.json, session_audit/cli-audit/CLI_MATRIX.json, session_audit/keyless/KEYLESS_MANIFEST.json, bin/lillucira-fb
- **CEO-3 WIDGET/CRANIA** — staged app, tabs, voice/cron, CDP overlay | alloc compute 20% mem 15% | artifacts: session_audit/lillucira/staged/www/index.html, session_audit/lillucira/staged/shell-server.mjs, session_audit/lillucira/staged/crania.json, session_audit/lillucira/staged/www/cdp-overlay.js
- **CEO-4 GAMES/NEMESIS** — nms package, hatch games/biomes, hexreg distributions | alloc compute 15% mem 20% | artifacts: session_audit/nms/, session_audit/hatch/HATCHES.json, session_audit/hexreg/REGISTER.json, session_audit/hexreg/ASSOCIATIONS.json
- **CEO-5 CDN/GITHUB** — updater, global manifest, 2h ingestion, releases | alloc compute 20% mem 20% | artifacts: bin/cdn-update, session_audit/cdn/cdn-manifest.json, session_audit/cdn/identity_ledger.jsonl, session_audit/cdn/GLOBAL_UPDATE.md

## Workers / capacity (live counts)
- Slots: {'available': 19, 'disabled': 4, 'standby': 22, 'key_optional': 3} total 48
- Hatches: 36 (crew */10, drift-checked)
- L1 swarm registry: 1009 agents; meta-swarm: 1009 nuclei x 2099 = 2117891 addressable L2 (sequential waves, cap 36 concurrent)
- Atomization register agents: 57; points ledger lines: 1383

## Models / CLIs / APIs by lane
- Local workbench models (inputs only): SmolLM2 GGUF, elysian-mini, p3pluc1 sample -> AAQ unitary catalog
- External reasoning lanes: opencode free models via CLI (historical), stronger verifier inline dispatch (nemotron/iceman)
- Systems: Maria gateway :8799 (auth), Agent API :8801 (auth), GitHub/gh (durable), shell-server PWA, mail-provider :2525/:8787
- Ban: NO OpenCode scaffolding for cross-model messaging (WO-NOOPCODE-001)

## Where documents live (itinerary for every agent)
- Index of everything: `docs/governance/REPO_DOCUMENT_LEDGER.json` (nemesis-ledger) + census appendix
- Durable vault: `Tarpy666/duat-vault` (main) docs/ via doc-vault-sync
- Local ledgers: factory_ledger, tickets/, checklists/ledger, gov/POINTS_LEDGER, customers/agent_api_ledger, hatch/crew_ledger, soak_ledger
- Start any session: `bin/meta-ontology rebuild` -> nucleus snapshot -> `bin/meta-ontology gate` (must pass margin)

## Top agents by points (atomization register)
| Recall | Call tag | Agent | Points | Tickets P/F/B |
|---:|---|---|---:|---|
| 1 | `@OLY1-CORE` | CEO-1 | 28 | 0/0/0 |
| 2 | `@OLY2-FLEET` | CEO-2 | 8 | 0/0/0 |
| 3 | `@OLY3-EMBODY` | CEO-3 | 18 | 0/0/0 |
| 4 | `@OLY4-WORLDS` | CEO-4 | 18 | 0/0/0 |
| 5 | `@OLY5-PUBLISH` | CEO-5 | 10 | 0/0/0 |
| 6 | `@OLY6-MARIA` | MARIA | 0 | 0/0/0 |
| 7 | `@OLY7-CUSTOMER` | CUSTOMER | 0 | 0/0/0 |
| 8 | `@OLY8-VERIFY` | VERIFIER | 0 | 0/0/0 |
| 10 | `@BIGPICKLE-CLI-E945` | BIGPICKLE-CLI | 40 | 4/0/0 |
| 11 | `@BUILDER-6C3B` | BUILDER | 320 | 32/0/0 |
| 12 | `@BUILDER-BIG-PICK-645A` | BUILDER-BIG-PICKLE | 208 | 21/0/1 |
| 14 | `@CLOCKTICK-A0C7` | CLOCKTICK | 58 | 6/0/1 |
| 18 | `@DIRECTIVE-EXECUT-4029` | DIRECTIVE-EXECUTOR | 80 | 8/0/0 |
| 22 | `@ICEMAN-CLI-3B45` | ICEMAN-CLI | 70 | 7/0/0 |
| 26 | `@KILO-TANDEM-FEEF` | KILO-TANDEM | 40 | 4/0/0 |
| 27 | `@MAIN-9583` | MAIN | 500 | 50/0/0 |
| 29 | `@NEMOTRON-CLI-745A` | NEMOTRON-CLI | 80 | 8/0/0 |
| 30 | `@OPENCODE-128C` | OPENCODE | 408 | 41/0/1 |
| 32 | `@OPENCODE-BIG-PIC-6E6A` | OPENCODE-BIG-PICKLE | 790 | 79/0/0 |
| 33 | `@OPENCODE-ICEMAN--1945` | OPENCODE-ICEMAN-FREE | 110 | 11/0/0 |
| 34 | `@OPENCODE-MAIN-25DD` | OPENCODE-MAIN | 1282 | 130/0/9 |
| 47 | `@SEED-DA5E` | SEED | 1018 | 113/22/1 |
| 49 | `@THING1-4727` | THING1 | 50 | 5/0/0 |

## Live update 2027-01-02T16:16:56Z (WO-APIUPDATE-001 via GitHub/Agent/Maria APIs)
- S4 surfaces: 18923=200, 9667=200 (alt restarted pid17498); titles recorded in docs/proofs/s4-surface-matrix.json
- Circuit: HALF_OPEN (pass-rate 0.96, bad_latest 2, Maria ok, gate ok)
- Autobackup: all 5 ceo-* branches merged to master; cron 7 */6 installed
- Session initiator: ceo-session-daemon (6-min buckets, ses_d878ab0feffecEGgHjqtCQR0cy)
