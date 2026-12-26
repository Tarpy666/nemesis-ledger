# Roll & Collect — Pixels Fab Proof #1

Child question: “Can you make a small toy that rolls and collects little paper balls?”

## Files

- `stl/chassis_scoop.stl`, `stl/wheel_shaft.stl` (print 2), `stl/test_puck.stl`
- `MANIFEST.json` / `MANIFEST.md` — parameters, parts, totals, print settings, BOM, known limits, physical status
- `ASSEMBLY.md`, `TEST_PROTOCOL.md`, `test_result_template.json`
- `mesh_checks.json` — read-back validation of every STL
- Generator: `bin/pixels-fab` + `lib/fab_stl.py` (pure stdlib; deterministic STL bytes except timestamps in docs)

## Status

Digital meshes: validated (watertight manifold, single component, positive volume, zero overhang in print orientation).
Physical print + table test: **pending** at a library/FDM printer (no printer in this runtime; not claimed as printed or tested).

## Quick library flow

1. Download/copy `stl/*.stl` to a USB stick or library computer.
2. Slice chassis ×1 and wheel ×2 (0.2 mm, 3 perimeters, 20% infill, no supports; brim for chassis).
3. Print, assemble per `ASSEMBLY.md`, run `TEST_PROTOCOL.md`, fill `test_result_template.json`.
