# Ghidra Static-Tagging & Mechanic-Extraction Checklist
*(For isolating deterministic state machines and hitbox/physics routines from reference binaries)*

## 0) Scope / Safety (before opening Ghidra)
- [ ] Define target mechanics (exact behaviors to extract).
- [ ] Confirm legal scope (owned/authorized binaries only; keep research/interop notes).
- [ ] Record binary identity (filename, SHA256, version/build, platform/CPU, endianness, compiler hints).
- [ ] Create a clean workspace (one Ghidra project per binary version; original read-only).
- [ ] Baseline reference (frame data/test clips/logs/known inputs-outputs).

## 1) Ghidra Project Setup
- [ ] Import with correct language/compiler spec; verify entry points/segments.
- [ ] Run auto-analysis; save pre-manual baseline snapshot.
- [ ] Enable analyzers (function ID/signatures, stack, switch/jump-table recovery, decompiler parameter ID, RTTI/vtable where applicable).
- [ ] Create label/namespace scheme (`SM_`, `PHYS_`, `HIT_`, `MATH_`, `DATA_`, `RNG_`).
- [ ] Create bookmark categories (`SM_CANDIDATE`, `SM_CONFIRMED`, `HITBOX`, `PHYSICS`, `TBD_VERIFY`, `DETERMINISM_RISK`).
- [ ] Create Function Tags (`state-dispatch`, `state-transition`, `hit-test`, `hurtbox`, `movement`, `collision`, `timer`, `fixed-math`, `table-driven`, `nondeterministic`).

## 2) Static-Tagging Taxonomy
- [ ] Use taxonomy consistently (SM_STATE_VAR/SM_DISPATCH/SM_TRANSITION/SM_TABLE/DET_OK/DET_RISK/HITBOX_DEF/HIT_TEST/PHYS_INTEGRATE/PHYS_COLLIDE/MATH_FIXED/PARAM_CONST).
- [ ] Evidence required recorded per tag.

## 3) Isolate Deterministic State Machines
- [ ] Find state-variable candidates (enum compares/switch/jump tables/if-else chains).
- [ ] Confirm dispatch (xrefs read/write, dispatcher shape documented).
- [ ] Map transitions (entry conditions, side effects, next state, trigger).
- [ ] Recover state enums/tables (Enum/DataType applied; bounds/index verified).
- [ ] Check determinism (RNG/time/thread/OS/heap deps flagged DET_RISK; frame/tick inputs confirmed).
- [ ] Extract mechanic rule (per-state invariants, constants with addresses/units).

## 4) Isolate Hitbox / Physics Routines
- [ ] Seed search (strings/symbols/imports/patterns: AABB/sqdist/abs/min/max/clamp).
- [ ] Locate data structures (Hitbox/Hurtbox/AABB/Vec/BodyState; fields/units documented).
- [ ] Identify hit-test routines (inputs/returns, overlap logic, filters/transforms).
- [ ] Identify physics integration (pos/vel/accel equations, fixed-point format).
- [ ] Identify collision resolution (penetration/snap/order/contact flags).
- [ ] Tie to state machine (hitbox enable/disable, physics mode, frame windows).

## 5) Evidence, Validation & Confidence
- [ ] Per-finding evidence block (address/function, tag, confidence, evidence, I/O, side effects, call graph).
- [ ] Confidence rules applied (High/Med/Low).
- [ ] Static cross-check (graphs/xrefs/constants/units sane).
- [ ] Determinism audit (DET_RISK listed; pure mechanic vs input/env separated).

## 6) Export / Handoff
- [ ] Rename/comment confirmed symbols.
- [ ] Apply final data types.
- [ ] Export artifacts (Ghidra archive/XML/JSON or tagged export + mechanic spec table).
- [ ] Traceability map (Mechanic -> Functions -> Data structs -> Constants -> Confidence -> Evidence).
- [ ] Record unknowns/TODOs.
- [ ] Version notes with binary hash.
