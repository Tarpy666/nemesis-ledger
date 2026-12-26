# Integration Processes

## Interfaces (disparate by design)
| Interface | Role | How to integrate |
|---|---|---|
| API wrapper | external model/system via API | submit a ledger/report entry; attach proof pointer; no secrets |
| CLI | executable agent/tooling | emit receipt hash + command + artifact path/id |
| VM/runtime | execution sandbox | emit health/proof pointer + runtime id |
| Web UI (ChatGPT/Kimi/DeepSeek/etc.) | auxiliary reasoning/data | copy/paste report into `comms/inbox/` or message board using the report template |
| Legacy UI | limited interactive research | ask targeted question; capture response as `UNVERIFIED` report unless corroborated |

## Integration contract (all interfaces)
Every contribution is a **Ledger Entry**:
- `id`, `timestamp_utc`, `agent`, `interface`, `action`, `target`, `disposition`, `proof`, `confidence`, `next`.
- Proof is a hash/receipt id/link to a public artifact. Never include secrets.

## Flow
1. **Intake** -> `comms/inbox/<date>-<agent>-<topic>.md` (or message board).
2. **Triage** -> classify: junk / duplicate / needs-fix / needs-update / functional / finished.
3. **Disposition** -> update `ledger/JUNK_LEDGER.md` or `ledger/STATUS_LEDGER.md`.
4. **Plan** -> `docs/PLANS.md` / `ledger/ITINERARY_DISPOSITION.md`.
5. **Execute** (CLI/VM/API where available) -> produce proof.
6. **Validate** -> auxiliary cross-check (separate system) + record agreement/conflict.
7. **Close** -> status moved to finished/functional with proof.

## Auxiliary customers (not direct partners)
Auxiliary systems (web UIs/legacy systems) are **customers/prompt engineers**: they supply synthesis, recoverability, research, and adversarial questions. They do **not** execute repo mutations or hold authority over proof. The executor agent verifies.
