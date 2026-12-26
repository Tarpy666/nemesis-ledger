# STAR FACTORY - Expansion Plan (v0.1)

Generated 2026-12-09T03:15:06Z. Grounded in: live scaffold (`ARCHITECTURE.md`, `SCAFFOLD_MAP.md`), OpenCode 1.18/1.19 primitives (agents/plugins/MCP/skills/permissions/subagents), and web research on Factory.ai Missions/Workstreams + 2026 agent-framework convergence (durable checkpoints, HITL, handoffs, tracing).

## 0. Position (the competitive bet)
A **local-first, sovereign, embodied agent factory**. Cloud factories (Factory.ai, Replit, Devin) sell hosted capacity; frameworks (LangGraph/CrewAI) sell orchestration code we can't afford to run on 7 GB aarch64 proot. We win on:
- **Sovereignty** - runs on the user's box/phone; no per-seat meter; BYO model.
- **Embodiment/access** - the Lillucira widget is the operator surface (unique).
- **Recoverability** - every atom is reversible and scored; greedy degradation when it isn't.
- **Determinism via a ledger**, not a heavy graph runtime.
We do NOT out-scale cloud factories on raw capacity; we out-own them on control, cost, and access.

## 1. Reuse map (scaffold -> factory role)
| Existing | Factory role |
|---|---|
| `/usr/local/bin/factory` (health-gated supervisor) | **control plane / scheduler** |
| tab shell `:9666` | **operator surface (Mission Control)** |
| `serve.mjs` `:9667` + `embed/` | **surface adapter / branding** |
| OpenCode 1.19.6 `:9668` (subagents/plugins/MCP/skills) | **worker runtime** |
| Codex app-server `:18923` | alternate worker runtime |
| physics oracle `:9670` (husky_core) | simulation/asset worker |
| `re/` pipeline (refpack/abin/rw4/retarget) | asset worker toolchain |
| `session_audit/` board | **ledger + receipts** |
| `.geese` harness | **boundary / refusal gate** |

## 2. Atomization - the Work Order (WO)
Everything is a WO. One schema, one state machine, one receipt. This is the atomic unit.

```yaml
apiVersion: starfactory/v0
kind: WorkOrder
id: WO-0007
title: "Retarget skater clip -> GLB"
objective: "Bake one .abin clip onto rigged skater.glb"
inputs:    [ "re/out_scene_full/abin_0000.abin", "embed/assets/skater.glb" ]
constraints:
  permissions:                       # OpenCode-native, last match wins
    - {action: edit,  resource: "embed/assets/**", effect: allow}
    - {action: shell, resource: "*",              effect: allow}
    - {action: "*",   resource: "*",              effect: deny}
  budget: {tokens: 120000, wall_seconds: 1800}
  boundary: geese
acceptance:
  - {run: "re/final_check.sh", expect_exit: 0}
  - {check: "glb.meshes == 20 and glb.anim_count >= 1"}
model_hint: big-pickle            # router may override
recoverability:
  checkpoint: "git rev-parse HEAD"
  revert:     "git reset --hard $checkpoint"
  score_min: 0.6
outputs: [pr, receipt]
depends_on: [WO-0003]
```

## 3. Itinerary - how we itinerize a WO
Every WO carries an explicit **route** (state machine); the scheduler topologically orders the DAG.

```
proposed -> triaged -> planned -> assigned -> running -> validating -> review -> merged -> done
                          \-> blocked      \-> failed -> quarantined
```
- **Triage** = classify signal, estimate recoverability, pick model/route.
- **Milestone** = a set of WOs with a **validation barrier**: no WO in milestone N+1 starts until milestone N passes all `acceptance`. (Borrowed from Factory.ai Missions.)
- **Fresh context per WO**: each WO runs as an OpenCode **subagent child session** (clean context; parent gets the report on idle). This is the anti-context-rot rule.
- **Itinerary record**: the ledger stores each state transition with timestamp, actor, model, tokens, verdict -> replayable.

## 4. Structure - agent org (OpenCode agents)
Defined as `~/.config/opencode/agents/*.md`; permission-scoped.

| Agent | mode | scope |
|---|---|---|
| `orchestrator` | primary | plan, spawn subagents, no direct edits |
| `builder` | subagent | edit+shell inside workspace |
| `reviewer` | subagent | read-only; deny edit/shell |
| `validator` | subagent | run acceptance commands only |
| `researcher` | subagent | webfetch/websearch + read-only |
| `auditor` | subagent | read ledger, score recoverability; deny edits |
| `gatekeeper` | plugin | geese boundary + confirm/audit on destructives |

Handoff = a WO passing from `validating` to `review`; the receiving agent inherits the WO + receipt, not the chat.

## 5. The Standard for other agents - "Agent Execution Standard" (AES v0)
A versioned contract any agent/tool/tab implements to join the factory. (Patterns from XBOX CLI: `--skill`, JSON output, `--confirm`+audit.)

1. **Manifest** `skill.json`: name, version, inputs, outputs, permissions, `--skill` self-describing text.
2. **CLI contract**: `--output json|json-compact`, `--dry-run`, `--confirm` for destructive ops.
3. **Exit codes**: `0` ok, `1` refused (boundary), `3` unknown outcome, `4` pending.
4. **Receipt**: emit one JSONL record per run -> `session_audit/factory_ledger.jsonl`.
5. **Recoverability gate**: destructive ops require declared `revert` + `score >= score_min`, else `ask`/block.
6. **Boundary**: all model/tool I/O may route through the geese gate; refusal is a state (`quarantined`), not a crash.

## 6. Ledger + documentation standard
- **One append-only source of truth**: `factory_ledger.jsonl` (event per WO transition, run, receipt).
- **Derived human board**: `SESSION_MESSAGE_BOARD.md` entries generated from the ledger (no hand-editing drift).
- **Per-WO packet**: plan + diff + test output + review verdict + recoverability score.
- Rule: if it isn't in the ledger, it didn't happen.

## 7. Build itinerary (phases -> deliverables)
- **P0 (now)**: freeze scaffold; publish AES v0 (this doc); `factory` gets read-only `status --json`.
- **P1**: WO schema + `factory_ledger.jsonl` + `factory enqueue|ls|recover`.
- **P2**: agent files (`builder/reviewer/validator/auditor`) + enforcement plugin (AES checks) + MCP tools.
- **P3**: Mission scheduler (DAG + milestone validation barriers) + fresh-context WO execution via subagents.
- **P4**: recoverability scoring + geese gate + quarantine/resume.
- **P5**: Mission Control tab in `:9666` shell (WO board, receipts, recover button).
- **P6**: publish AES + adapter so Codex app-server / other agents join as workers.

## 8. Competitive matrix (honest)
| Dimension | Star Factory | Factory.ai | LangGraph | CrewAI | Cloud Devin/Replit |
|---|---|---|---|---|---|
| Sovereign/local | **yes** (phone/proot) | no | lib-only | lib-only | no |
| Cost | **~free (BYO model)** | per-seat/plan | infra | infra+managed | credits |
| Embodied/access UI | **yes (Lillucira)** | no | no | no | no |
| Durable checkpoint | thin ledger (build) | yes | **yes** | partial | yes |
| Determinism | explicit WO DAG | workflow | **strong graph** | implicit | yes |
| Model independence | **yes (router)** | yes | yes | yes | no |
| Recovers from refusal | **yes (gate state)** | n/a | manual | manual | n/a |
| Runs on 7 GB ARM | **yes** | no | heavy | heavy | n/a |

## 9. Constraints / risks
- **RAM 7 GB aarch64**: no LangGraph/AutoGen runtime; thin Python/node ledger + OpenCode workers only.
- **proot/cron flakiness**: supervisor + watchdog; never `pkill -f <term>` that matches own cmdline (board J).
- **Dormant `geese purge` (execute mode)**: feeds the recoverability gate; keep dormant per user.
- **Heavy deps absent** (rpcs3/blender/bun): asset WOs run via pure-Python `re/` path.

## 10. First three atoms
- **WO-001**: write AES v0 spec file (`session_audit/AES_v0.md`) + `factory status --json`.
- **WO-002**: `factory_ledger.jsonl` + `factory enqueue/ls/recover` (no destructive).
- **WO-003**: agent files + enforcement plugin (validate one real WO end-to-end).
