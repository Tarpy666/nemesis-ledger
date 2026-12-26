# Game sourcing, registers, compression, NMS adaptation

## Registers (created 2026-12-26)
- `ledger/games/GAME_REGISTER.{md,json}` — every documented game (id, title, status landed/downloaded/queued/deferred, source id, license, path, biomes).
- `ledger/games/BIOME_REGISTER.{md,json}` — every biome (built-in-games + aperture social + game-source) with NMS biome, amalgamate flag, planet target, NMS EXML path.
- `ledger/games/AMALGAMATION_REGISTER.{md,json}` — amalgamation plans (components -> target planet/NMS biome).
- `ledger/games/sourcing_queue.json` — archive.org queue (only archive.org / gog-unlocked.com per `SOURCE_POLICY`).

## Cadence
- cron `*/5 * * * * flock -n -w 20 /tmp/opencode/game-sourcing.lock /root/.opencode/bin/game-sourcing refresh` (5-minute loop).
- Each tick: sync queue -> archive config, fetch ONE eligible queue item (disk-headroom guarded), extract small zips into `embed/games/<id>/` with `SOURCE.json` sha256 provenance, recompose registers, adapt biome -> NMS EXML + planet register, compress infra/small binaries, append `session_audit/games/sourcing_runs.jsonl`.
- Existing `17 */6 * * * archive-fetch` cron retained.

## Compression (never deletes originals)
- `bin/infra-compress`: rolling `bin+lib` snapshot -> `/opt/opencode-rebrand/store/infra/infra-binlib.tar.xz` (`xz -t` verified; 2.67MB raw -> 528KB, ratio 0.198, sha256 in manifest).
- Small uncompressed game binaries -> `/opt/opencode-rebrand/store/games/small-game-binaries.tar.xz` (only when free >= 1500MB).
- Full 6.3GB Skate 3 binary compression deferred: root disk 98% full (~2.4GB free).

## NMS compatibility (build-only; no asset extraction)
- `lib/nms_bridge.py`: `write_biome_exml()` generates our own `.exml` patches + idempotent planet-register entries per amalgamated biome -> `session_audit/stage30/mods/games/<biome>/NMS_<BIOME>.exml`.
- Boundary: never unpack PAK/MBIN/PAK assets; `bin/nms-boundary-check` policy `runtime-telemetry-only`.
- NMS client not installed on host (no Steam/Proton/wine) -> runtime load/unload proof blocked until client present.

## Font engine independence
- PXLF (`lib/pxl_font.py`, `bin/font-engine`, `agnostic.pxl` 95 glyphs) derives from system fonts, NOT from games. It is usable with zero games and is already served live at widgetcast `:9777/agnostic.pxl`.
