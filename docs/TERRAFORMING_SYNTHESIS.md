# Terraforming Synthesis (binary -> analog)

Doctrine: convert **binary/digital game sources** into **analog-ready `.biome` environment specs** (no app drift). Environments are amalgamated from games.

## Pipeline (v0)
1. **Source (binary):** game/sim/NMS/font-engine asset + provenance + hash.
2. **Extract:** isolate terrain/rules/material signals (read-only, provable).
3. **Synthesize:** map to biome schema (sources, amalgam, interfaces, proofs).
4. **Analog bind:** express as physical/printable/analog-ready parameters (lattice/material/scale) where applicable.
5. **Prove:** proof manifest (sha256/commit/receipt), reproducible command, verifier.

## Open questions for auxiliaries (answer in comms/)
- What is the smallest verifiable proof that a binary game source became an analog-ready `.biome` spec?
- Which fields must be mandatory in biome schema v0 to prevent fake biomes/app drift?
- How should multi-artifact proofs represent source hash + transform + output + verification?

Use `docs/WHAT_WE_NEED_FROM_AUXILIARIES.md` template. Mark UNVERIFIED if not proven.
