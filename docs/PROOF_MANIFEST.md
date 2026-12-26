# Proof Manifest (v0)

## Goal
Make proof unambiguous across CLI/VM/API/web-UI/legacy reports.

## Proof object
```json
{
  "schema": "nemesis.proof.v0",
  "id": "RCPT-<sha256-or-ulid>",
  "utc": "2026-12-26T00:00:00Z",
  "target": "REPO-|BIOME-|TASK-...",
  "producer": {"agent":"...","interface":"cli|api|vm|webui|legacy"},
  "artifacts": [
    {"kind":"git-commit|file|log|screenshot|url|hash","ref":"...","sha256":"...","note":""}
  ],
  "claim": "what this proves",
  "result": "pass|fail|partial|unverified",
  "verifier": {"agent":"...","interface":"...","utc":"...","result":"..."}
}
```

## Rules
- One proof may include multiple artifacts; list them all (cardinality explicit).
- Identity: prefer `sha256` content hash; fallback to immutable commit/receipt ID.
- Executor proof can close status. Auxiliary report alone = `unverified` corroboration.
- Conflicts are recorded, not overwritten.
