# Identification System

## IDs
- `REPO-<name>` — GitHub repo.
- `BIOME-<slug>` — biome/environment unit.
- `TASK-YYYYMMDD-<seq>` — planned work item.
- `RCPT-<hash>` — executor receipt/proof.
- `AUX-YYYYMMDD-<system>-<seq>` — auxiliary report (web/legacy/API).
- `JUNK-<seq>` — junk/duplicate/graveyard record.
- `STAT-<seq>` — status ledger record.
- `CUST-AI-<MODEL>-<seq>` — AI customer agent slot in the nucleus (e.g. `CUST-AI-CHATGPT-001`, `CUST-AI-GEMINI-001`); intrinsic customer identity, independent of model weights.
- `AI-CUSTOMER-INTAKE-<MODEL>-<YYYYMMDD>-<hash6>` — customer intake request; `hash6` = first 6 hex of `sha256("<ENTITY>|<TARGET>|<REF>")` (deterministic, reproducible from the intake header alone).

## Registered AI customers (nucleus slots)

| customer_id | request_id | entity | target | ref | status | proof |
|---|---|---|---|---|---|---|
| `CUST-AI-CHATGPT-001` | `AI-CUSTOMER-ALLOCATION-20261231-001` | CHADGBT_NODE | NEMESIS_STORE_SCAFFOLDING | (baseline) | active | `docs/customers/CUST-AI-CHATGPT-001.contract.json`, ticket `TKT-51b61e4cd4548e74` |
| `CUST-AI-GEMINI-001` | `AI-CUSTOMER-INTAKE-GEMINI-20270102-f08637` | GEMINI_NODE | NEMESIS_STORE_SCAFFOLDING | `ab863bd` | active | ticket `TKT-69d9269ee86f83f7`, `docs/customers/CUST-AI-GEMINI-001.contract.json` |

- Gemini derivation: `ref_hash = sha256("GEMINI_NODE|NEMESIS_STORE_SCAFFOLDING|ab863bd") = f0863705290a9dbb7e07304db2109558ce1e3243badccb1ffa2a6a2c1a55e4de`; request hash6 = `f08637`.
- Gemini slot tuple (7-D ASCII-HSL, SBWM-v1.0 registration scope): `T_i = <BIN_ID=9996, GLYPH=☷ U+2637, (x,y)=(0,6), ASCII='`' (96), H=5°, S=81%, L=40%>`; `∑V·ρ = 1 ≤ Σ_sub = 2` (ChatGPT+Gemini slots) PASS. Derivation + gates in `docs/customers/CUST-AI-GEMINI-001.contract.json`.
- Gemini interface: agent-api `127.0.0.1:9996` via `.stx` proxy `http://127.0.0.1:6660/__node__/9996/agent/CUST-AI-GEMINI-001/<action>`; MCP tool schema `docs/customers/CUST-AI-GEMINI-001.mcp-tools.json` (transport = agent-api CLI/HTTP; native MCP JSON-RPC not claimed live).

## Status values (lifecycle)
`planned | active | blocked | needs-fix | needs-update | functional | finished | junk | duplicate | graveyard | quarantined | unverified`

## Validation values (separate from lifecycle)
`unverified | validated-claim | conflict | executor-proof`
- Auxiliary reports may yield `validated-claim` or `conflict` (corroboration only).
- Only executor proof can move lifecycle to `functional/finished`.
- `disposition` (keep/merge/refactor/archive/delete-candidate/graveyard) is separate from lifecycle status.

## Minimum record (machine-friendly)
```json
{
  "id": "STAT-0001",
  "utc": "2026-12-26T00:00:00Z",
  "kind": "repo|biome|task|proof",
  "target": "REPO-example",
  "status": "needs-update",
  "source": "cli|api|vm|webui|legacy",
  "proof": "RCPT-...",
  "notes": "one line"
}
```

## Proof rule
No `finished/functional` without proof pointer. Auxiliary reports can mark `validated-claim` or `conflict`, but executor proof closes the item.
