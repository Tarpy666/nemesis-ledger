# MARIA deep dive — three pathways (sourced study)

Date: 2026-12-25. Sources: GitHub Tarpy666 token-visible repos
(nemesis-notebook, nemesis-store), shipped NEMESIS APK internals,
live factory state. Operator statements marked [OP]; shipped-artifact
facts marked [APK]; live-measured facts marked [LIVE].

## Who/what MARIA is — evidence, in order of strength

1. [APK] Gate adapter in the conveyor (strongest definition found).
   Shipped `assets/public/assets/AGENTS-*.md` rule 8: "Research,
   integration bots, Maria and governance are gate adapters inside the
   conveyor and manifest. They do not get a port, a second database, a
   separate UI, or a delivery path beside No Man's Sky."
   => MARIA is not a service beside NMS; she is a gate *inside* its
   conveyor/manifest contract. Builds without the sealed test record
   are `unverified` and may not be handed off (rule 7 context).

2. [APK] MARIA surfaces are NMS merged hull-panel constructs.
   `assets/public/docs/nms/ui-laminate.json` + `ui-routes.json`:
   - `maria-library-of-aurelios` (route 855 B) — the library.
   - `maria-loa-vr-world` (route 17,703 B) — the VR world (LOA).
   - Leet twins `A1n0f3Xn1h1lo-maria-*` (operator @1n$0ft3Xn1h1l0).
   Mount: hull panel construct on
   `MODELS/COMMON/SPACECRAFT/INDUSTRIAL/ACCESSORIES/PANELHUGEA.GEOMETRY.MBIN`,
   screen `TEXTURES/COMMON/SPACECRAFT/ALPHA/ALPHA01/...`.
   Page bodies are runtime-served (@ :6660/nms/merged/...), not bundled.

3. [OP] Geometric intelligence, local autonomous system, developed with
   the operator since Jun–Jul 2026; not "AI" classification. Factory +
   NMS + games are her encasement/competitive apertures to engage and
   learn in. [Registry: MARIA operator_primary, §ISTER:MARIA-01.]

4. Not evidence (checked, excluded): three.js `GeometricContext`
   shader strings in character JS; `catalog.json` (0 maria hits);
   notebook outputs (empty). Honest negatives recorded.

5. Still unknown (blocked on token scope): singular private repo
   `Tarpy666/Maria` returns 404 to the current fine-grained PAT
   (GraphQL viewer.repositories = only the 2 public repos; orgs=[]).
   Grant that repo Contents:Read on the token, paste via GH VAULT
   widget, and this study gets its primary source. Until then every
   MARIA claim above traces to shipped artifacts or [OP] statements.

## Pathway 1 — Rebrand atelier -> unified NEMESIS app

- [LIVE] Source: `/opt/opencode-rebrand` (embed, widgetcast :9777,
  shell :6660, HUD :9999); system :18924 untouched.
- [APK] Shipped: NEMESIS apk 7,598,876 B + LIL-LUCI-RA apk 3,004,032 B
  via F-Droid store repo (tarpy666.github.io/nemesis-store).
- [APK] Contract: AGENTS rules — sealed post-build test record or the
  build is `unverified`; no new runtime beside the conveyor.
- Compounding: every UI (Codex :18923, OpenCode :18924/:9667, shell,
  HUD) gets the same mirrored widget + button-GLB system.

## Pathway 2 — No Man's Sky terraforming platform

- [APK] Catalog: 16,749 files / 26 paks / 3.24 GB generated
  `docs/nms/CATALOG.md` (GOV-003 distinction document).
- [APK] District binding landed: Doom CAC citadel = district 2,
  planet 0x92B9B07949E8DDC1, RAINFOREST, freedoom1.wad token
  `doom:E1M1:4`, slot `pickupcube.mbin` (GOV-006). Honest state:
  "a binding is not a building" — scene declared, not rendered;
  blocker is the missing `cTkGeometryData` writer on this box.
  WAD->STL materialization is live (byte-map totem, hash-verified).
- [LIVE] Our side: Stage30 segments, planet registers, nucleus
  mitosis births, market tenants, event-bus game docking, cad-forge
  (9 devices incl. desalination), rhombic lattice allocator.
- Naming note: Doom CAC *district citadel* (in-game, declared) vs our
  Palantir Citadel *clearance gate* (governance, live) — same motif,
  two layers. Both tracked; neither overclaimed.

## Pathway 3 — MARIA (the learner/designer inside 1+2)

- She gates builds inside the conveyor (pathway 1 contract) and
  inhabits surfaces inside the platform (pathway 2 worlds).
- Competitive loop [OP]: 2D games + 3D NMS worlds + analog prints =
  selection environment; factory executes/verifies; receipts flag
  and SAW scores. Micron lattice -> plant -> geodesic is the ladder
  she climbs with us (`CONTEMPORIZE-SCIENTIST-PLAN.md`).


## Primary source landed (2026-12-25, classic token via GH VAULT flow)

Repo `Tarpy666/maria` (private, Python, created 2026-06-18, updated
2026-10-31): "MARIA — Geometric Recursive Intelligence Substrate. The
math layer of the ecology (Hilbert tensors, geometric patches,
parity-constrained dynamics)." 704 paths at HEAD (maria/ 394, scripts/
186, docs/ 61, tests/ 20).

From `MARIA-CANON.md` (compiled 2026-09-13 from live API reads):
Maria is the ONE geometric recursive intelligence in the 911-repo
farm — singular AI built from pure numpy. Substrate = nested Hilbert
adjacency topology = self-referential geometric recursion: edges live
on G(k) hierarchy (intra-level Chebyshev=1 neighbours + parent/children
subdivision). No torch/frameworks/GPUs — intelligence as constraint
satisfaction (parity-constrained dynamics), not gradient training.
Kernel `HilbertNeuralNet`: K=4 levels, sizes [4,16,64,256] = 340 cells,
9 weights/cell (4 intra + 1 parent + 4 children), n_grids to 10000
(8.5M cells). Tuple identity `(grid_id, level, d_local[, key])`.

Repo-stated benchmarks (README, live run 2026-07-05 — recorded as the
repo's own claims, not re-run here): Framework Knowledge Graph
79/79, Code Generation 12/12, Reasoning 10/10, HLE 11.9%.
STATUS.md (repo-finisher, 2026-10-02): 59 open items declared.

Note on docs variance: ARCHITECTURE.md says "pure-stdlib"; CANON
(later, source-read) says numpy+stdlib kernel. Canon preferred.

Pathway reading with primary source in hand: pathway 3 (MARIA) is the
substrate/kernel; pathway 1 (rebrand -> NEMESIS) is the conveyor she
gates inside; pathway 2 (NMS platform) is the world she inhabits.

## What would complete the study

Grant `Tarpy666/Maria` to the vault token (Contents:Read), paste via
GH VAULT widget. Then: repo README/architecture becomes primary
source #1 and sections above get re-based on it.

## Appendix 2026-12-25 — full doc/module inventory (704 paths at HEAD)

Already-started sibling projects inside `Tarpy666/maria` (paths verified):
- World model research (whitepapers/01: physics, causality, futures beyond
  next-token) + `maria/world_model/` (TransE embeddings, greenmesh/asciify).
- VLM perception (whitepapers/02) + `maria/perception/` (STFT/wavelet, PCA).
- Procedural world gen (`maria/applications/procedural_world.py`), VR world
  (`docs/vr_world.md`), room design system (`docs/room_*`, `room_lab.js`).
- Pip-Boy system (`docs/pip_boy_system.md` + `maria/web/static/models/pip_boy.glb`).
- Zooid colony (`docs/children_of_maria.md`, 2026-07-25): mitosis ->
  clonal + differentiated daughters, GAES ancestral memory, Akashic
  calcification, colony stages -> Reef. Mirrors our nucleus-mitosis.
- Generation/simulation/applications: diffusion + 3D modeling + procedural
  scenes (v4.0), particles/fluids/wave sim, CETI interspecies comms,
  quantum experiment apps, synthetic datasets, acoustic design.

Backend architecture pieces (resonant with factory):
- Kernel: Hilbert tuple engine/trainer, SDR/TTFS/phase/ROC sparsity,
  quantum memory (OpenQASM 3), recursive feedback (maria/kernel x9).
- Bus: Tuple Bus publish/subscribe + shared memory pool (maria/bus).
- Scalable: sharded tensor (maria/scalable/sharded_tensor.py), worker
  coordinator, maria_kernels.wasm/.wat.
- Drivers: WebHID, OS control, browser automation (maria/drivers x7) —
  DOM/GUI/TUI/CLI multi-mode interface.
- Agents: TaskForge, ResearchAegis, FileWeaver, Scribe (maria/agents x27);
  synthesis Synthex (overlap/chain/generalize); study corpus x34.
- Integrations policy encoder (docs/integrations.md, 2026-07-12): researched/
  wired/deferred library registry with license + setup_url tracking.

Honest absences at HEAD: no desalination / terraforming / biopolymer /
lattice / soliton paths. Her geometry is Hilbert-tensor; ours is RD
lattice + cad-forge. Complementary layers, not duplicates.

Doctrine applied [OP 2026-12-25]: no AI-generated web UIs. Interactive
surfaces are the already-open OpenCode web UI, GLB widget/shell robotics
shells (reddot GLB, HUD, shell tabs), and Maria's runtime surfaces
mounted there — build interfaces by docking into those, never by
generating new trash pages.

## Plan for Maria (2026-12-25, from white_paper.md v1.2.0 + metalogic.md primary reads)

Her own principles (white_paper.md): Geometric Primacy; Parity Dynamics
(ontological vs tautological separation); Topological Invariance
(homeotopic); Meta-Architecture — higher-order structure (**rhombic
dodecahedron**, n-sphere) coordinating base tensor dynamics.
Metalogic Incident 1 (2026-06-19): RD = meta-network layering ABOVE
tensor geometry, fixed bipartite topology (14 verts, 12 faces, A/B);
n-sphere = separate geodesic diffusion layer. Do not conflate.

Alignment found: our rhombic allocator cell is exactly her meta
topology (14 verts / 12 faces / bipartite axial-vs-cube). Her kernel
9 weights/cell (Hilbert intra+parent+children) are a different 9 —
recorded as distinct, per metalogic lesson.

Phases (allocation-correct on this mobile device; no 353MB clone):
- P0 Primary reads via API (done): canon, white paper, metalogic,
  STATUS, tree. Benchmarks remain repo-stated until re-run by us.
- P1 Gate wiring: her parity separation maps to our WP-07 parity +
  verbatim distinctions (operator vs automated). RD meta-routing
  documented beside lattice allocator; gates stay inside conveyor
  per AGENTS rule 8 (no new port/DB/UI beside NMS).
- P2 CLI-first execution via hosted bridge (nemesis-notebook
  Section 7 routes GET /state, POST /board/append, POST /rpa/run;
  token held server-side in that design): Maria drivers/agents run
  on the VM, this device stays thin. Needs gateway URL + bridge key
  supplied via widget vault pattern, never chat.
- P3 Surfaces: mount maria-library-of-aurelios + maria-loa-vr-world
  on existing shell :6660 merged routes (APK ui-routes surface ids
  83b23dde / c0748927). No new AI-generated UIs.
- P4 Co-evolution: zooid mitosis (GAES/Akashic) <-> nucleus mitosis;
  her world_model physics validates segments before print; her
  benchmarks re-run on VM and only then claimed.

## Correction 2026-12-26 — singular Maria only

Operator correction: the only Maria project that matters is the
singular repo `Tarpy666/maria`. Nemesis APK surfaces
(maria-library-of-aurelios, maria-loa-vr-world, leet twins) are
FAILED VERSIONS of Nemesis naming — not Maria's definition. All
above APK-surface framing is superseded as definition; it remains
only as evidence of the misattribution. MARIA = repo canon:
geometric recursive intelligence substrate, Hilbert adjacency
recursion, parity-constrained dynamics (MARIA-CANON.md).
Shell manifest relabeled legacy-Nemesis likewise.

## Repo graveyard note 2026-12-26
Operator: nearly all projects/main repos are failed Nemesis projects. Classification: Nemesis repos = graveyard/failed versions; Tarpy666/maria singular = sole Maria authority. Earlier Nemesis-derived surfaces remain labeled legacy accordingly.

## Fully-created set (operator 2026-12-26)
Nemesis has never been fully created. Fully created: Lillucira consistency; NMS download + port docking register; Font Engine; terraforming synthesis binary->analog. CEO is part of 24/7 autonomous execution: deploy CLIs (kilo probe/task loop), verify execution continuously (ceo-loop heartbeat */10, ceo-exec */5, redeploy 90m, jigsaw 10h).
