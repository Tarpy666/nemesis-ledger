# 24/7 Cycle Plan (no babysit) — grounded in existing scaffolding

## Principle
No heartbeat junk. Every cycle does real work: pick a real backlog item → dispatch to a working model session (selector auto-switched, keyless) → run acceptance → ticket+receipt → advance ledger. If a model is rate-limited, router auto-switches selector and continues; `selfheal` keeps a keyless executor available. No keys, no "blocked", no waiting for me.

## Scaffolding (already real)
- Truth/ledger: `bin/truth verify`, `lib/wo.py` + `session_audit/workorders` (WO-001..013 done; WO-006, WO-DEPLOY-ITER2B_V3-fc744f8b ready), `session_audit/factory_ledger.jsonl`, dock/exit+delivery gates (`bin/ticket`,`bin/receiptctl`, rules #7/#8).
- Execution: `bin/prompter`/`lib/prompter.py` (build-only gate, inject, `switch_model` real selector POST+read-back, 429 auto-switch), `lib/router.py` slots, `bin/selfheal` (expands CLIs, enforces local/bash), `bin/slotnow`.
- Compiler/deploy: `lib/ideac*`, `session_audit/IDEA_COMPILER/` (28 upgrades done, 9 built / 7 deployed, 2 built_not_deployed: iter2b_v4_v2,v4_v3).
- Knowledge: `SCAFFOLD_MAP.md`, `ARCHITECTURE.md`, `STAR_FACTORY_PLAN.md`, `GEESE_WHITEPAPER.md`, research/synthesis, session audit.

## 24h Loop (bin/cycle24) — runs unattended
Each iteration (default 10 min, backs off on idle; wakes on reset window):
1. **SENSE**  `truth verify --json` + `selfheal` + `route status`. Facts only (db sessions/exec/failed, built_not_deployed, WO ready, slot availability).
2. **PICK** (deterministic, first match):
   - ready WO (`wo next`) — real acceptance exists.
   - truth drift: `built_not_deployed` → verify+deploy receipt; `failed_to_execute` session → re-dispatch with working model.
   - `session_audit/backlog.jsonl` (curriculum items) — must carry `artifact+accept` (build-only).
3. **DISPATCH (team = sessions)**  create/reuse a worker session; `prompter.switch_model` to a proven keyless executor (iceman/flint/muse-ember/subq-savant/nemotron-lightning; probe-ranked) OR auto-pick; inject the WO/backlog prompt. On 429/quota/unavailable → auto-switch selector + retry (route_inject). local/bash fallback for shell-verifiable items.
4. **VERIFY**  run acceptance commands; only pass on green evidence.
5. **RECEIPT+ADVANCE**  `ticket dock/exit` + `receiptctl deliver` (read-back) + `wo advance` (requires verified ticket) + ledger/log. On fail: requeue same item (no new vague task), rotate model.
6. **EXPAND**  when backlog empty, generator turns gaps (SCAFFOLD_MAP/IDEA_COMPILER upgrades/truth drift) into concrete `artifact+accept` backlog items; never idle-spin.

## Daily cadence (UTC)
- **00:00 UTC** opencode free pool resets → selfheal reactivates cooled slots; drain ready WOs first.
- **Every 10 min** cycle24 iteration (sense→pick→dispatch→verify→receipt).
- **Hourly** truth drift audit (failed_to_execute, built_not_deployed, stale summary).
- **On 429** instant selector auto-switch + continue (no human).
- **On empty backlog** auto-generate next curriculum items from real gaps.

## Curriculum / expansion backlog (build out, in order)
A. **Stabilize & close loop (now)**
   - WO-006: build `lib/surface_probe.py` (proxy 9667 vs direct 9668, model id) + pass acceptance.
   - WO-DEPLOY-ITER2B_V3-fc744f8b: verify manifest cpm_hash + bundle.
   - Deploy/verify `iter2b_v4_v2`, `iter2b_v4_v3` (truth drift) → receipt.
   - Reconcile 1 `failed_to_execute` session (re-run with working model, record outcome).
B. **Factory hardening**
   - `bin/factory` unified CLI (status/run/dispatch/verify) wrapping truth/wo/prompter/route/receipt/selfheal.
   - `bin/cycle24` daemon (this plan, unattended) + pid/log/state.
   - WO quality: fix WO field/schema drift (`state` vs `status`, accept schema) so `wo next/dispatch` is fully automatic.
C. **Research → executable curriculum (from existing docs)**
   - Mine `SCAFFOLD_MAP.md` open items + `IDEA_COMPILER/UPGRADES.json` + `STAR_FACTORY_PLAN.md` into `backlog.jsonl` (each item = artifact+accept).
   - Gaps to productize: RW4 mesh decode, retarget->glb bake, serve/embed automation, OpenClaw/Freebuff tab config (ports) — each becomes a WO with acceptance.
D. **CLI / API / SDK surface (own the interface)**
   - `bin/factory` (CLI) — stable JSON contract.
   - local HTTP control API (small, loopback) mirroring CLI for agents/SDK.
   - Python SDK (`lib/factory_sdk.py`) + shell examples; agent dispatch uses it (no manual prompting).
E. **Scale the team (sessions/agents)**
   - Dispatcher: per ready WO spawn a builder session (named `wo:<id>`), set selector to working model, inject WO prompt+accept; parallel where DAG allows (WO-004 DAG).
   - Reviewer/verifier: independent session verifies acceptance + evidence; only then advance.
   - Self-prompting: after a verified merge, dispatcher auto-picks next WO (no human). `selfheal` guarantees a runnable executor.

## Proof / control
- `bin/truth verify` = source of truth. `session_audit/router/cycle24.jsonl` = cycle log. Tickets+receipts = evidence. `bin/slotnow`/`bin/route status` = which model is active. 
- Nothing "runs" unless it produced an artifact/green acceptance + verified receipt.
