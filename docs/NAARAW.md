# NAARAW (widgetcast + rider/widget engine)

## What it is
NAARAW is the single GLB widget/cast host used by Nemesis surfaces. It renders rider GLB characters (three.js engine by default) and bridges real agent activity into embodiment reactions.

## Runtime surfaces
- Host server: `http://127.0.0.1:9777` (`/opt/opencode-rebrand/widgetcast/server.py`, `cast.html`)
- Endpoints: `/health`, `/selfheal`, `/vault/status`, `POST /vault/github` (local vault only), `/maria/status`, `POST /maria/ask` (queues `session_audit/router/maria_inbox.jsonl`)
- Embed assets served from `/opt/opencode-rebrand/embed/` (allowlisted): `naaraw-widget.js`, `reddot.js`, `embed.js`, `button-glb.js`, `body-*.js`, `agent.js`, `pxl-font.js`, etc.

## Engine
- `naaraw-widget.js`: engine switch `?engine=three` (default) uses local `/vendor/` three.js foot-bone engine; `mv` legacy viewer is deprecated.
- Listens to opencode `/event` SSE and maps session/message/tool activity to `naaraw:react` + `NAARAW.act(...)` (thinking/message/tool/patch/done/error/permission).
- Pushes GameState snapshots (riders/brains/clips/positions/transitions) to server bus; consumes controller commands back over SSE.

## UI controls (cast)
- `FLOAT` (Document PiP), `EXPAND`, `GH VAULT` (local vault POST), `BG INTERACT` (hides overlays; exposes Google/background plane), `UI` restore.
- AR/GLB buttons wired via `button-glb.js` (`data-task-orchestrator`, `luci:task-orchestrator` event, GLB icon/animation).
- Embed `embed.js` applies AR flip to composer/input-wrapper/thread-composer/header surfaces.

## Identity / tandem
- Agent ASCII/meta-tag register: `ledger/AGENT_ASCII_REGISTER.json` (Nemesis ledger). NAARAW is controlled by opencode/kilo/maria tandem; no secrets in UI.

## Proof / boundaries
- Public-safe: no tokens/keys in DOM/logs. Vault token goes only to local widgetcast `/vault/github`.
- BG INTERACT and AR/GLB dispatch are code-patched; runtime browser proof required (shotbot/Playwright).
