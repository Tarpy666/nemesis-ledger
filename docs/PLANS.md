# Plans

## P0 — Public ledger (now)
- [x] Make `nemesis-notebook`, `nemesis-store` private.
- [x] Create single public repo `nemesis-ledger`.
- [x] Publish scaffold/integration/ledger docs + comms folders.

## P1 — Inventory & junk rectification
- [ ] Build authoritative private-repo inventory (name, purpose, last push, size, language, health).
- [ ] Classify every repo: `keep | merge | refactor-to-biome | archive | delete-candidate | graveyard`.
- [ ] Identify duplicates/mirrors (`A1n0f3Xn1h1lo-*` mirrors, nemesis-* game set, l2l/l4l variants).
- [ ] Produce JUNK_LEDGER evidence rows (why junk, proof pointer).

## P2 — Biome unification
- [ ] Define `.biome` spec v0 (game-amalgamated environment; no app drift).
- [ ] Map valuable tools (maria, factory-workspace, djinn-factory, nms-terraforming-platform, asset-conveyor, font/pxl, CAD/lattice) into biome modules.
- [ ] Refactor by amalgamation (game source -> biome -> proof), not by app feature.

## P3 — Validation loop
- [ ] Each executor action gets a receipt/proof pointer.
- [ ] Auxiliary systems cross-check via report template; conflicts recorded.
- [ ] Only proof-backed items move to `finished/functional`.

## P4 — Unification/refactor completion
- [ ] Delete/quarantine confirmed junk (recorded first).
- [ ] Publish only sanitized, proofed public artifacts.
