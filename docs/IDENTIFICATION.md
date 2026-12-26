# Identification System

## IDs
- `REPO-<name>` — GitHub repo.
- `BIOME-<slug>` — biome/environment unit.
- `TASK-YYYYMMDD-<seq>` — planned work item.
- `RCPT-<hash>` — executor receipt/proof.
- `AUX-YYYYMMDD-<system>-<seq>` — auxiliary report (web/legacy/API).
- `JUNK-<seq>` — junk/duplicate/graveyard record.
- `STAT-<seq>` — status ledger record.

## Status values
`planned | active | blocked | needs-fix | needs-update | functional | finished | junk | duplicate | graveyard | quarantined | unverified`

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
