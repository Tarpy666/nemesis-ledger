# Scaffolding

## What a Nemesis scaffold is
A scaffold is a **reproducible `.biome` environment** assembled from game/environment sources, not an “app”. It binds:
- **Source** (game/environment assets + provenance) -> **Biome** (world/rules/terrain) -> **Interface** (API/CLI/VM/web-UI/legacy) -> **Proof** (receipt/hash/validation).

## Minimum scaffold shape
```
biome/<name>/
  BIOME.md                 # intent, boundaries, non-goals (no app drift)
  sources/                 # provenance only; no secrets; pointers/hashes
  ledger/                  # local disposition entries (promoted to /ledger)
  interfaces/
    api/ cli/ vm/ webui/ legacy/
  proofs/                  # receipts, hashes, validation reports
  status.json              # machine-readable state (see IDENTIFICATION)
```

## Build rules
1. **Game-first amalgamation.** Environments come from games/sim sources; combine, do not invent “fake biomes”.
2. **No app creep.** If it behaves like a product/app surface, refactor into a biome/environment module.
3. **Small, verifiable units.** One change -> one proof.
4. **Quarantine junk.** Unknown/duplicate/legacy goes to junk ledger before deletion.
5. **Public-safe.** Public repo holds plans/docs/ledgers/indexes/proof pointers only; private repos hold code/assets until unification.

## Promotion path
`private work` -> `proof` -> `ledger entry` -> `status ledger` -> (after unification) public artifact pointer.
