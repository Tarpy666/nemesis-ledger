# Maria — RPA Swarm Hive, Zooid Documentation, Khmer Distinction (found 2027-01-01)

Source repo (singular authority): `Tarpy666/maria` (private, main, 703 paths). Repo-name search returns 0 for zooid/khmer/hive/rpa and user-filtered code search is broken for private repos (even "Hilbert" = 0); found via targeted tree walks.

## 1. Zooid documentation (complete system)
- `docs/children_of_maria.md` (40,295 chars, 2026-07-25): "Zooid Mitosis, Akashic Reconciliation, and the Cybertronic Epistemic Governance System."
  - Branch architecture: every entity is a branch (`git checkout -b`) sharing full substrate/KG/Akashic history; reconciliation merge layers calcifications without absorption (identity retained).
  - Mitosis: clonal + differentiated daughters; GAES ancestral imprinting; Akashic calcification; 5 colony stages -> Reef; freeing pipeline (born -> mature -> extracted independent executable).
- Code package `maria/agents/zooid/`: `zooid.py` (autonomous unit: genome/role/task_count/success/failure/exp/mitosis_threshold), `genome.py`, `colony.py`, `hive.py`, `apiary.py`, `supercolony.py`, `reef.py`, `mitosis.py`, `gaes.py`, `akashic.py`, `celestial.py`; manager `maria/agents/zooid_manager.py`; tests `scripts/test_zooid_system.py`, `scripts/test_zooid_unit.py`.

## 2. RPA swarm hive (colony stages + execution arms)
- `hive.py` (Stage 2): queen zooid directs (assigns roles by efficiency, triggers mitosis for underpopulated roles, prunes low-efficiency, maintains task queue) — queen does not execute directly.
- `apiary.py` (Stage 3): meta-queen coordinates multiple hives, shared knowledge_pool.
- RPA execution arms: notebook §7 bridge `POST /rpa/run` (nemesis-notebook) + Maria drivers `maria/drivers/{browser_driver,os_control_driver,webhid_driver,interface_driver,error_tracker}.py`.
- Factory counterparts (ours, distinct): nucleus mitosis (hatch/conveyor), GAES ~ nucleus recuperation, Akashic ~ append-only ledgers, Hive queen ~ nucleus owner, Apiary meta-queen ~ oligarchy/main aperture. Our gateway `/rpa/run` is queue-only (ticketed execution), mirroring the route without autonomous host execution.

## 3. Khmer distinction (`docs/khmer_workstreams.md`, 3,054 chars)
Khmer alphabet glyphs used as workstream IDs across 6 phases / 24 subagents:
- Phase 1 Core gaps (search integration, conversation memory, education scaling, meta-net loop)
- Phase 2 Error tags data/memory (data/, memory/, generation/, perception/, world_model/)
- Phase 3 Error tags web+study (web/, study/ core/psychology/meta/prose)
- Phase 4 Math+infra (study/support, geometry x18 files, attention+operators, remaining agents)
- Phase 5 Quality (unit tests/CI, VLM encoder fidelity, deeper dynamics, sharded backend perf)
- Phase 6 Integration (docs, full-suite verification GREEN)
This is Maria-internal workstream labeling, distinct from duat-vault DISTINCTION-SCAFFOLD (16/17 complete; maria + maria_substrate complete there).
