# Physical Test Protocol — Roll & Collect

The first proof must be modest and physical. Record everything in `test_result_template.json`; a result without measured numbers is not a pass.

## Setup

- Printer: any FDM printer with ≥0.4 mm nozzle. Material: PLA/PETG. Settings: 0.2 mm layers, 3 perimeters, 15–25% infill, no supports.
- Print 1× chassis, 2× wheels, 1× optional puck. Record print time, material, measured key dimensions (ruler/calipers).
- Surface: smooth, flat table (e.g., library table). Targets: 2 crumpled paper balls (~20 mm) + 1 test_puck (Ø16×8 mm), or 3 similar light targets ≤22 mm.

## T1 — Roll test

1. Assemble the toy (see ASSEMBLY.md). Place on table, mark start.
2. Push gently forward 300 mm in a straight line without lifting.
3. **Pass:** rolls ≥300 mm smoothly without binding, wheels stay on, lateral deviation ≤30 mm over 300 mm.

## T2 — Collect test

1. Place the 3 targets on the table in a line with 150 mm spacing.
2. Starting behind the first target, push the toy forward 350 mm in a straight line through all 3 targets; do not touch targets by hand.
3. **Pass:** all 3 targets end up behind the front lip of the scoop (inside the trough against the back wall or ramp) and none fall out the sides during the push.

## T3 — Gentle carry (optional, informational)

1. With targets in the trough, lift the chassis 50 mm vertically while keeping it level.
2. **Pass (optional):** at least 1 target remains in the trough. Open-top scoop may spill if tipped; note the result honestly.

## T4 — Structure & safety

1. Inspect for layer cracks, sharp edges, loose wheels. Debris from a failed print must be discarded.
2. **Pass:** no cracks after T1–T2; no sharp edges; small parts kept away from children under 3 (choking hazard).

## Verdict

The physical proof passes only if **T1 pass AND T2 pass** and `test_result.json` is filled with measured values and at least one photo per test. Until then status remains `pending_physical_print_and_test`.
