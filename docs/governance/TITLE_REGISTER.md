# Nemesis Ledger — Title Register (Branch Bifurcation)

Main control aperture (CEO of all CEOs): **MAIN CEO — Nemesis Control Aperture** (`master`).

| Title | Branch | Role/Scope | Version channel | Cross-synthesis |
|---|---|---|---|---|
| MAIN CEO — Nemesis Control Aperture | `master` | final ledger/control aperture; promotes verified updates | `main` | all |
| CEO-1 CORE / Conveyor & Receipts | `ceo-1-core` | factory conveyor, tickets, receipts, truth/verification | `core-v*` | CEO-2, CEO-5 |
| CEO-2 CLI FLEET / Slots & Keyless Runtimes | `ceo-2-cli-fleet` | CLI matrix, slots/circuit-breaker, keyless shims, runtimes | `fleet-v*` | CEO-1, CEO-3 |
| CEO-3 WIDGET/CRANIA / Interface & CDP | `ceo-3-widget-crania` | staged UI/PWA, CDP overlay, crania, mailbox/dashboard | `widget-v*` | CEO-2, CEO-4, CEO-5 |
| CEO-4 GAMES/NEMESIS / Worlds & Distribution | `ceo-4-games-nemesis` | NMS/games, hatches/biomes, distribution maps, assets | `games-v*` | CEO-3, CEO-5 |
| CEO-5 CDN/GITHUB / Publish & Global Update | `ceo-5-cdn-github` | cdn-update, raw manifest/release, soak/proof publishing | `cdn-v*` | CEO-1, CEO-3, CEO-4 |

Rules:
- Bifurcation: each CEO subtitle branch is created from `master` and carries its own version/update stream.
- Promotion: autonomous updates may run in branches, but only verified (ticket+receipt+hash/raw==local where applicable) changes are promoted to `master`.
- Cross-synthesis: integrations across organizations/branches are recorded in `session_audit/gov/BRANCH_LEDGER.jsonl` with evidence refs.
- Public/private: no secrets/PII beyond approved contact fields in public artifacts.
