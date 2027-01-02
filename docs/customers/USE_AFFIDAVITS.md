# Customer Use Affidavits

Generated: 2027-01-02T15:24:57Z | WO-AFFIDAVIT-001

## Environments
- **E1-browser-pwa** Browser / PWA shell: a11y=responsive breakpoints 640/1024; installable PWA when served; keyboard-operable tabs | integration=/api/tabs; /api/crania; /api/update; SW offline cache | proof=customer retest seq12/13 served routes 200
- **E2-cdp-host-page** CDP transparent overlay on arbitrary host pages: a11y=Esc/outside retract; prefers-reduced-motion; handle-only account (no passwords) | integration=embed cdp-overlay.js; DOM snapshot -> hex ledger events | proof=session_audit/proofs/cdp-injection-proof.json ok=true
- **E3-naaraw-widget** Naaraw widget/engine characterization: a11y=virtual embodiment agency/communication interfaces; pose/body retarget signals | integration=naaraw:react events; body-arbiter/source/apply | proof=8 Naaraw sources hashed in META_DIMENSIONAL_ONTOLOGY.json; runtime surface = alt shell when running
- **E4-shell-tabs** Tabbed CLI shell (OpenCode-first): a11y=native buttons/inputs preserved; native text inputs not GLB-covered (a11y exceptions documented) | integration=16 CLI tabs manifest; keyless shims | proof=button-depth-audit plain2d=0 both surfaces
- **E5-mailbox-dashboard** Mailbox + soak dashboard: a11y=auto-refresh status; plain-language ok/attention | integration=/api/update; soak_ledger.jsonl; local mail provider | proof=dashboard.html + agent endpoint lifecycle

## Affidavits (per customer)
- **CUST-AI-CHATGPT-001** (ai_agent): envs=['E1-browser-pwa', 'E2-cdp-host-page', 'E5-mailbox-dashboard'] alloc={"mode": "virtual default", "analog": "optional", "physical_actuation": "opt-in (default false)", "storage": "persistent artifact-backed", "compute": "lease-based on_demand"} metrics={"slots_available": 19, "cdn_seq": 12, "ledger_events": 11}
- **CLASS-ENTERPRISE** (enterprise_agent): envs=['E1-browser-pwa', 'E5-mailbox-dashboard'] alloc={"mode": "virtual", "storage": "persistent", "audit": "ticket+receipt required"} metrics={"audit": "verified exits + receipts read-back"}
- **CLASS-HUMAN-OPERATOR** (human_operator): envs=['E1-browser-pwa', 'E2-cdp-host-page', 'E4-shell-tabs'] alloc={"mode": "virtual shell", "customization": "visual allocation spec tokens"} metrics={"one_click": "bin/one_click audit"}
- **CLASS-ACCESSIBILITY** (accessibility_user): envs=['E2-cdp-host-page', 'E3-naaraw-widget', 'E5-mailbox-dashboard'] alloc={"mode": "virtual embodiment first", "analog": "optional assistive interfaces, human-in-loop"} metrics={"accessibility_features": ["reduced motion", "keyboard retract (Esc)", "voice guarded", "handle-only identity"]}

## Rubric atomization (per dichotomy)
- [pass] **public/private** — public artifacts contain no secrets/PII beyond approved contacts :: secret-pattern scans + redaction lists
- [pass (hardware pending)] **virtual/analog** — virtual default; analog optional; Phi/Psi bidirectional :: contract + meta D2/D3 + sim bridge proof
- [pass] **model/agent/substrate** — identity != weights; models replaceable :: contract distinctions + plurality rule
- [pass (tunnel pending creds)] **local/hosted** — self-hosted shell/ZIP + notebook VM launchers + tunnel gateway :: SELF_DEPLOYMENT.md (notebook/F-Droid/vault)
- [pass] **stable/ephemeral** — lease TTL + heartbeat; sessions ephemeral, records persistent :: agent-api leases + swarm1009 TTLs
- [pass] **deterministic/model-generated** — provenance labeled per statement; fallbacks explicit :: OLIGARCHY_STATEMENTS provenance fields
- [pass] **approved/waiver** — gaps disclosed as waivers with owners :: checklist not_filled evidence + snapshot gaps
- [half_open] **open/closed circuit** — half-open proceeds cautiously; hard trips open :: CIRCUIT_BREAKER.json half_open bad=2

## Validation
```json
{
  "crew_tick": {
    "due": 36,
    "drift_hatches": 14,
    "second_run_ok": true,
    "aperture_ok": true,
    "note": "drift = changed assets detected vs register (conveyor working); immediate rerun due=0 ok=true"
  },
  "point_scanner": {
    "circuit": "half_open",
    "pass_rate_last100": 0.96,
    "bad_latest": 2,
    "points_ledger_lines": 1383
  },
  "jigsaw": {
    "rows": 1394,
    "sessions": 200,
    "out": "session_audit/jigsaw/SCOREBOARD.md"
  },
  "gate_ceo1": "pass (see rebuild-proof; rechecked in WO-REBUILD-PROOF-001)"
}
```
