# Checklist Ledger Report

Generated: 2026-12-31T14:37:24Z
Entries: 5

## 1. CEO-1 CORE — Factory conveyor/tickets/receipts execution
- id: `63c2ac505bc0718d`
- ts: 2026-12-31T14:37:19Z interval: 2026-12-31T09:47:56Z..2026-12-31T12:59:00Z
- WO/ticket/receipt: WO-ARCH-001,WO-HEXSCAN2-001 / TKT-43683e7878186e2f,TKT-12453f3f464c0881 / delivered
- score: **100.0%** (6/6 filled, 0 not filled)
- markers:
  - [x] Dock ticket before work :: WO-ARCH/HEXSCAN2 docked before execution
  - [x] Aperture/atrium association built :: ASSOCIATIONS.json 1162/1162; reconcile orphans=0 extras=0 duplicates=0
  - [x] DOM->ledger analyzer implemented :: lib/dom_ledger.py + arch tests pass
  - [x] HSL->STL->STX->Morpheus distribution mapped :: DISTRIBUTION.json 1162/1162 classes reported
  - [x] Exit+verify+receipt delivered :: both tickets exit pass verified; receipts delivered
  - [x] No secrets exposed :: no PAT/token values emitted

## 2. CEO-2 CLI FLEET — Hatch/crew conveyor + slot reality
- id: `a11d79c57e771d84`
- ts: 2026-12-31T14:37:19Z interval: 2026-12-31T09:47:57Z..2026-12-31T10:22:38Z
- WO/ticket/receipt: WO-HATCH-001,WO-SOAK-48H-001 / TKT-4779db26a26c1913,TKT-b7d25e7bb48d844a / delivered
- score: **66.67%** (4/6 filled, 2 not filled)
- markers:
  - [x] Per-CLI hatch registers built :: HATCHES.json 36 hatches hex_id len 12
  - [x] Crew conveyor executed :: crew_ledger tick ok=true due=0 skipped=36 alloc metrics present
  - [x] 10-min cron installed :: crontab */10 flock crew-conveyor
  - [ ] Slot circuit-breaker reconciled to live truth :: slots summary still 0 available / 48 broken; refresh WO pending
  - [ ] CLI acquisition/token-efficiency scoring automated :: WO-CLI-ACQUIRE-001 not yet executed
  - [x] Exit+verify+receipt delivered :: HATCH + SOAK tickets verified/delivered

## 3. CEO-3 WIDGET/CRANIA — CDP overlay + mailbox UI
- id: `090f45024eaff3f9`
- ts: 2026-12-31T14:37:19Z interval: 2026-12-31T09:47:56Z..2026-12-31T13:57:13Z
- WO/ticket/receipt: WO-CDP-001,WO-MAIL-001 / TKT-5add8c526f153aa5,TKT-20adff03e4998426 / delivered
- score: **83.33%** (5/6 filled, 1 not filled)
- markers:
  - [x] CDP transparent overlay/AR retract delivered :: cdp-overlay.js + server route + smoke 200/200
  - [x] OpenCode-first tabs preserved :: index.html contains data-tab=opencode
  - [x] Handle-only account field (no password) :: no password input in overlay/index
  - [x] Mailbox UI delivered :: staged/www/mailbox.html present
  - [ ] Real arbitrary external-page CDP injection proven :: staged/demo only; WO-CDP-REAL-001 pending
  - [x] Exit+verify+receipt delivered :: CDP and MAIL tickets verified/delivered

## 4. CEO-4 GAMES/NEMESIS — Ontology/risk/task program + game/biome mapping
- id: `553ca867350087cd`
- ts: 2026-12-31T14:37:20Z interval: 2026-12-31T12:59:12Z..2026-12-31T13:00:07Z
- WO/ticket/receipt: WO-ONTO-001,WO-HEXSCAN2-001 / TKT-e631ae315beba129,TKT-12453f3f464c0881 / delivered
- score: **83.33%** (5/6 filled, 1 not filled)
- markers:
  - [x] Ontology matrix created (5 customer classes) :: session_audit/gov/ONTOLOGY.json
  - [x] Risk governance simulation/planning-only :: RISK_GOVERNANCE.md no actionable bio/weaponization instructions
  - [x] Task program workstreams created :: TASK_PROGRAM.json 7 workstreams
  - [x] Game/biome distribution mapping :: DISTRIBUTION.json classes include game/widget/vehicle/building etc
  - [ ] Per-workstream team hatches/cron automated :: WO-TEAM-SWARMS-001 pending
  - [x] Exit+verify+receipt delivered :: ONTO/HEXSCAN2 receipts delivered

## 5. CEO-5 CDN/GITHUB — CDN publish + soak proof + mail mirror
- id: `477ea9cc510a8c3d`
- ts: 2026-12-31T14:37:20Z interval: 2026-12-31T09:47:57Z..2026-12-31T13:57:13Z
- WO/ticket/receipt: WO-SYNC-001,WO-SOAK-48H-001,WO-MAIL-001 / TKT-5809924cd8b75645,TKT-b7d25e7bb48d844a,TKT-20adff03e4998426 / delivered
- score: **83.33%** (5/6 filled, 1 not filled)
- markers:
  - [x] Real CDN publish executed :: cdn-update RC=0 GLOBAL_PUSH_SUCCESS seq=9 raw==local sha match
  - [x] 2h cadence + cron installed :: manifest update_interval_hours=2; cron 0 */2
  - [x] 48h soak watchdog+dashboard live :: soak_ledger tick ok=true; dashboard.html; cron */10
  - [x] Non-SMTP proof channels live :: GitHub issue #2 comment + raw soak-status.json + ntfy 200
  - [ ] External Gmail inbox delivery proven :: blocked without relay/creds; direct MX 550 not authorized; local mailbox+mirror only
  - [x] Exit+verify+receipt delivered :: SYNC/SOAK/MAIL tickets verified/delivered
