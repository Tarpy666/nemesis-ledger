# Recursive Self-Improvement Itinerary (continuous)

Principle: public scaffold ships imperfect, then continuously upgrades. Every cycle must add new data/proof or explicitly record a blocked waiver — never a silent repeat.

## Cadence (already installed crons, flocked)
| Loop | Cadence | Role |
|---|---|---|
| autoworker_watchdog | */3 min (+@reboot) | daemon ensure, delivery self-heal |
| point-scanner | */5 min | score amendments per ticket/agent, circuit eval |
| crew-conveyor | */10 min | hatch ticks, allocation metrics |
| soak-watch | */10 min | 48h proofs/dashboard (restartable windows) |
| ceo-loop | */10 min | self-prompt turn-start (fixed continuity session) |
| ticket-bot / ceo-exec | */5 min | ticket + CEO execution |
| guard | */15 min | defect auto-fix |
| cdn-update | every 2h | real publish: bundle/ZIP/manifest seq++ |
| mail/agent/maria ensures | */5 min | authenticated local services stay up |

## Per-model / per-swarm update loop (each execution itinerized)
1. **Execute** via ticketed WO (dock → work → verified exit → receipt).
2. **Score** via point-scanner amendment bound to ticket (no silent completions).
3. **Compress/update inputs**: local models are workbench inputs — AAQ recompress changed weights (`bin/assoc-quant` / `bin/unitary-model build`) into the unitary catalog; catalog hash changes iff inputs change.
4. **Republish**: cdn-update (seq++) + GitHub contents (docs/proofs) — raw==local + sha verified.
5. **Visual validation**: unpack fresh ZIP in clean dir, serve bundled server, curl routes + title check (customer retest pattern).
6. **Recuperate**: `bin/meta-ontology gate` must pass for CEO-1; oligarchy statements refreshed when dispositions change; nucleus snapshot rebuilt.

## Current upgrade queue (honest, in order)
1. Public HTTPS hosting for PWA (Pages/custom domain/tunnel) — bundled-server served mode proven; hosted URL pending.
2. External Gmail relay creds — non-SMTP proof channels active.
3. Robotics hardware verification + printed scaffold test — simulation/readiness only today.
4. Remaining blocked-confirmed: S4-SHELL-HARDEN-002 (live-surface proofs), COMPRESS-PCODE-003 (arm64 natives).
5. Frontier: MCP/A2A transport for agent endpoint (currently authenticated localhost HTTP + CLI).

## Rescaffold proof standard
Packaged artifacts are quarantinable: move `session_audit/cdn/*.tar.gz|zip` out, re-download all from public manifest by SHA256/size, unpack, serve, then regenerate. If any step fails, the release is not public-ready — no exceptions.
