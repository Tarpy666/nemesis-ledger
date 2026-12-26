# .biome Schema v0

## Purpose
Define the smallest verifiable unit: a **game-amalgamated environment** (not an application).

## Required fields (`status.json`)
```json
{
  "schema": "nemesis.biome.v0",
  "id": "BIOME-<slug>",
  "name": "<human name>",
  "status": "planned|active|blocked|needs-fix|needs-update|functional|finished|quarantined|graveyard",
  "disposition": "keep|merge|refactor|archive|delete-candidate|graveyard",
  "sources": [
    {"kind":"game|sim|nms|font-engine","ref":"<id/path/url-pointer>","provenance":"<how obtained>","hash":"<sha256 optional>"}
  ],
  "amalgam": ["BIOME-..."],
  "interfaces": ["api","cli","vm","webui","legacy"],
  "proofs": ["RCPT-..."],
  "notes": "one line"
}
```

## Rules
- At least 1 game/sim/NMS/font-engine source with provenance (no fake/synthetic biomes).
- No app surface as primary artifact; interface is a binding, not the product.
- `status` = lifecycle; `disposition` = repo/asset decision (separate axes).
- Every `functional/finished` requires >=1 verified proof in `proofs/`.
- Public repo stores schema/docs/manifest pointers; private repos hold raw assets until unification.
