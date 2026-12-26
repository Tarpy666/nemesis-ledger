# Pixels → STL Fabrication Package — Roll & Collect

**Child question:** “Can you make a small toy that rolls and collects little paper balls?”
**Design:** `roll_n_collect` v1.0.0 · Generated 2026-12-26T22:20:42Z · Units mm · Schema `nemesis.fab_package.v1`

## What this is

A print-ready, tool-free rolling scoop toy: a chassis with an integrated front ramp scoop and open drop-in axle channel, plus two identical wheels with integral shafts (and an optional test puck). The digital meshes are validated here; the physical print and table test happen at any library FDM printer (see `TEST_PROTOCOL.md`).

## Parts

| Part | Qty | STL | Dimensions (mm) | Volume (cm³, solid) | Solid PLA mass (g) |
|---|---:|---|---|---:|---:|
| chassis_scoop | 1 | `stl/chassis_scoop.stl` | 82.0 × 21.6 × 36.0 | 27.617 | 34.25 |
| wheel_shaft | 2 | `stl/wheel_shaft.stl` | 30.0 × 30.0 × 24.5 | 4.461 | 5.53 |
| test_puck | 1 | `stl/test_puck.stl` | 16.0 × 16.0 × 8.0 | 1.604 | 1.99 |

Total printed pieces: **4** · solid volume **38.14 cm³** · solid PLA mass **47.3 g** (typical printed 30–55% of solid with 15–25% infill).

## Print settings

- FDM, 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15–25% infill, **no supports**, brim recommended for chassis.
- Print every STL **as-oriented (Z up)**. Overhang area in this orientation = 0 mm² for all parts.

## Translation chain

- 1. child question -> functional requirements (rolls on a table; collects small light objects; no tools; printable on any 0.4 mm FDM printer)
- 2. requirements -> parametric geometry (mm): chassis profile with open axle channel + ramp scoop; wheel disk with integral shaft; optional puck
- 3. geometry -> closed manifold triangle meshes (lib/fab_stl.py: simple-polygon extrusion + annular/cylinder solids)
- 4. meshes -> binary STL (millimetres) written to stl/, then re-read from disk and validated
- 5. STL -> library slicer (0.2 mm layers, 3 perimeters, 15-25% infill) -> print -> assembly -> physical test (TEST_PROTOCOL.md)

## Assembly (short)

- 1. Print chassis_scoop.stl x1 and wheel_shaft.stl x2 as-oriented (no supports).
- 2. Remove brim/strings; test that a wheel shaft slides into either open end of the chassis side channel with light friction (0.3 mm radial clearance).
- 3. Insert one wheel's shaft into the channel from the z=0 side (disk outside the chassis, its 1 mm collar touching the chassis face). Insert the second identical wheel flipped, shaft from the z=36 side; the shaft ends meet near the centre with ~1 mm gap.
- 4. Place the toy on a flat table: the two wheel shafts must seat in the top of the channel arch (centre 15 mm above table) and the front scoop lip must hover ~0.4 mm above the table. Assembled envelope is ~83 x 50 x 30 mm.
- 5. If wheels can slide outward axially, press them fully inward; optional tape on the outer shaft ends is enough (the toy is not designed to be thrown or lifted by the wheels).

## Known limits & safety

- The scoop is open on top: it collects while pushed along a table; it is not a sealed container and will spill if tipped or lifted abruptly.
- Targets must be light and <= ~22 mm tall for the ramp lip / back wall to capture them.
- Not waterproof; not food-safe; small parts are a choking hazard for children under 3 — supervise children and do not put parts in the mouth.
- FDM shrinkage/over-extrusion may tighten the 0.3 mm radial axle clearance; sand the channel lightly if binding.

## Physical status

**pending_physical_print_and_test** — printed: False, tested: False.

Blocked by: No 3D printer attached to this runtime and no human operator at a library with a printer. Digital meshes are validated; physical capability is NOT claimed.

Take stl/*.stl to any library/FDM printer, follow ASSEMBLY.md and TEST_PROTOCOL.md, fill test_result_template.json, and attach one photo per test. Acceptance = roll 300 mm straight + collect 3/3 light targets.

## Mesh validation

all_ok = **True** — see `mesh_checks.json`.
