# Aetherion P0 (simulation-only starter)

Host: Debian 12 aarch64 (Android/proot), 8 cores, 7.4GiB RAM, no NVIDIA, no MuJoCo/PyBullet/Blender installed, no physical robotics hardware detected. Execution mode: **simulation/digital-twin only** until hardware is confirmed.

## Artifacts
- `continuity_schema.sql` — SQLite WAL schema (tasks/checkpoints/receipts/manifest_entries).
- `receipt_gate.py` — task state machine + receipt promotion gate (no VERIFIED_COMPLETE without matching RCPT sha256).
- `resource_daemon.py` — MemAvailable poll/circuit-breaker (default floor 350MB).
- `morphology_compiler.py` — canonical morphology JSON + MJCF compiler (quaternion norm check).

## Boundaries
- No physical actuation.
- No `git push`/destructive ops without explicit operator approval.
- No upstream source mutation (cp -al/copy sandbox pattern).
