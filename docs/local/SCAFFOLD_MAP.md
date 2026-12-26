# SCAFFOLD MAP — Lillucira access-layer stack

Generated: 2026-12-08T16:22:19Z. Source: live port probes + `/root/.opencode/ARCHITECTURE.md` + `/opt/opencode-rebrand/docs/`.
Companion artifacts: `session_audit/SESSION_DIFF_4WAY.md`, `/tmp/opencode/sessions/*.txt`.

## Live status (after `factory start`, 5/5 up)

| port | service | state |
|---|---|---|
| 9666 | tab shell (`shell/server.mjs`) | up |
| 9667 | `serve.mjs` rewrite proxy -> 9668 | up (1.19.6) |
| 9668 | real OpenCode 1.19.6 (rebrand target) | up (1.19.6) |
| 18923 | Codex Web (`codexui-android` + app-server) | up |
| 18924 | system OpenCode 1.18.31 (untouched) | up |
| 9670 | physics oracle (`physics/server.py`) | up |
| 18935 | Hermes WebUI | up (was down; recovered by factory) |
| 19824 | legacy `luci_server.py` | retired/down |
| 4097/4098 | legacy rebrand proxy | retired/down (superseded by serve.mjs/factory) |

## Layers

1. **Host** - `gptos` Android app -> `libproot` Linux userland (not ours).
2. **Access layer (product = Lillucira)**
   - `:9666` tab shell; tabs OpenCode(9667)/Codex(18923)/Hermes(18935)/OpenClaw(null)/Freebuff(null); lazy iframes + `/api/health`.
   - `:9667` `serve.mjs`: rewrites real OpenCode HTML, injects `embed/` (`embed.css/js`, `config.json` brand+character, NAARAW widget, `/__luci__/*`, `/__shell__/*`, strips CSP/XFO).
   - `embed/sync-to-codex.sh` mirrors embed into Codex dist; `reddot.js` floating GLB button -> iframe 9667.
3. **Engines** - alt OpenCode 1.19.6 (`:9668`, string-patched `oc-2->luci`); system OpenCode 1.18.31 (`:18924`, locked); Codex app-server -> `codex-cli 0.155.1`.
4. **Physics / mechanics oracle** - `physics/husky_core.py`: HUSKY MuJoCo + ONNX policy, `step(v,h)` -> sim -> pelvis/board/wheel state; `:9670`; `ps3dec.py`.
5. **RE / asset pipeline** - `games/Skate 3 [BLUS00760]` (+ BLES00760/BLUS30464 pulls); `re/` (`refpack`, `extract_big`, `eb`, `abin`, `rx2_skeleton`, `skate_abin`, `rw4`, `assemble_retarget`, `bake_retarget_glb`, `retarget_world`, `export_all`); `refs/humanoid_skateboarding`; `skate-mod/SK8V-1.1.10.zip`; `bin/luci-*`; `fetch/archive-fetch.mjs` (@6h cron).
6. **Factory / supervisor** - `/usr/local/bin/factory {start|stop|restart|status|logs}` (health-gated over 9668/9667/9666/18923/18935; logs `/tmp/luci-factory`); `luci` (9668+9667 pair); `oom-guard.sh`.
7. **State/audit** - `~/.local/share/opencode/opencode.db`, `opencode.jsonc`, `AGENTS.md`/`ARCHITECTURE.md`, `session_audit/`.

## Tool inventory

- **Present:** node 22.23.1, npm 10.9.8, python 3.11.2 (+venv: mujoco 4.1.0, onnxruntime 1.32.0, numpy 2.4.6), sbcl 2.2.9, git 2.39.5, codex-cli 0.155.1, opencode 1.18.31 + 1.19.6, ghidra `/opt/ghidra` (JDK 25, headless-patched).
- **Absent (roadmap gaps):** `rpcs3` (attempted, hard-blocked in proot - see board I), virtual-gamepad/uinput bridge, `blender` (headless retarget bake), `bun`.

## Contract conventions to adopt (from XBOX CLI research)
- Per-surface/tab `--skill` manifest so the swarm learns a tool from the tool itself.
- `--output json|json-compact` hard contract instead of prose.
- Destructive ops gated by `--confirm` + opt-in local audit log (gate on recoverability, not on model willingness).

## Open items
- OpenClaw / Freebuff tabs unconfigured (port null).
- RW4 mesh geometry decode (body parts) -> glTF; retarget -> widget (board M).
- Rebrand is overlay-only; no editable HTML in the 212M binary (customizations live in `serve.mjs` INJECT).
