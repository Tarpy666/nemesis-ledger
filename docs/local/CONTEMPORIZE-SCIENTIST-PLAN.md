# Contemporize — scientist plan (thresholding / integration / logic)

Date: 2026-12-25. Basis: live execution at time of writing (below), operator directive
(binary->analog, biopolymer synthesis, CAD/desalination, MARIA geometric intelligence).

## What exists now (contemporized inventory, live-verified)

- Sessions: 626 total, 421 executed, 77 failed_to_execute (`bin/truth verify`, sources agree).
- Builds deployed: 9/9. CAD devices: 9 (incl. desalination). Substrates: 6 (pla_bio … biopoly_mycelium).
- Event bus: 82 events, 2 games P-code-docked to NMS; 5 planets registered.
- Receipts: every verified exit auto-flags CEO thread + registers
  (`session_audit/router/receipt_register.jsonl`) — execution is observable, not narrated.
- Persistent worker advancing (msgs/tools counted per tick); Kilo tandem executes via
  direct CLI; widget vault holds keys without chat transit.
- Printable now: `rhombic_cell_pla_bio.stl` (sha256 in print manifest) — drop-in for any
  FDM slicer/printer. No printer is attached in this environment; estimates are labelled.

## Thresholding (gates expand with altitude; fail-closed at every rung)

| Gate | Threshold | Current measured |
|---|---|---|
| Epistemic parity (WP-07) | mesh volume == spec volume (exact verts/faces) | exact by construction; drift reported, never hidden |
| Geometric advantage | RD area < equal-volume cube area | 0.8909× (27-cell manifest) |
| Printability | wall ≥ substrate min_wall; downward-area fraction < 0.35 | wall 2.697 ≥ 1.6 ✓; 0.3333 ✓ (symmetric — all orientations equal; supports or two-half print required) |
| Material conservation | elements sum to 1.0; mass = volume × density | cad-forge decompose enforces; green score pla_bio desal 0.982 |
| Execution health | guard OK; truth sources agree; seeded stalls = 0 sustained | guard OK; stall detector + reprompt live |
| Receipt integrity | verified exit ⇒ delivered + flagged + registered | 100% of verified pass (register rows) |

## Integration ladder (binary -> analog, attenuating with existing print tech)

- L0 Binary spec: lattice allocator grid/cell/substrate (lib/rhombic_lattice.py).
- L1 Printable STL (today): orientation scored, wall adapted, shell/solid mass +
  filament estimates labelled. Existing FDM/resin printers consume this unchanged —
  this is the attenuation step: no molecular assembler required to start.
- L2 Grown biopolymer: mycelium/chitin substrates (cad-forge profiles exist) —
  same geometry, grown not printed; wall solver already adapts (min_wall 3.0).
- L3 Assembled plant: desalination device (RD membrane cells + vessel + tanks) as
  built manifest; interstitial lattice channels are the transport paths.
- L4 Terraform/geodesic: Stage30 doctrine (mantle drafting → geodesic reactors →
  replication). Competed for in simulation first: 2D games + 3D NMS worlds are the
  selection environment; analog prints are the physical exam.

## Logic (how MARIA + factory reason together)

1. MARIA (geometric intelligence) proposes/optimizes geometry in her encasement.
2. Factory executes her geometry through cad-forge/lattice allocator (binary) and
   print bundles (analog), under dock/exit tickets.
3. Thresholds above decide pass/fail mechanically — no claim survives a failed gate.
4. Receipts flag back to CEO thread + register; SAW/Jigsaw score the execution.
5. Failures feed the next design iteration (quarantine recovery, orientation/support
   strategy for the 0.3333 downward fraction, substrate swaps).

## Next scientific moves (queued, in order)

1. Support strategy for RD overhangs: two-half print split at equator plane; re-score
   downward fraction per half (target < 0.10 with supports counted as sacrificial mass).
2. BCC-translation tiling (true space-filling placement) vs bbox placement —
   quantify packing 0.25 → 1.0 and channel topology change.
3. Soliton transport estimate across interstitial channels (channel cross-section
   from lattice geometry; flux bounds labelled as estimates).
4. Substrate sweep on identical geometry (pla_bio vs mycelium vs resin_uv):
   mass, green score, wall — one geometry, six analog outcomes.
