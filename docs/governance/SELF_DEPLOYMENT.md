# Self-Deployment Architecture — Reconciliation (found in old repos)

Status: **found + reconciled 2027-01-01**. This replaces any GitHub Pages / enterprise framing.
Sources (live GitHub reads this session):
- `Tarpy666/nemesis-notebook` README + tree (`nemesis_fleet.ipynb`, `environment.yml`, `requirements.txt`)
- `Tarpy666/nemesis-store` tree (`downloads/`, `fdroid/repo`, `index.html`, `privacy.html`, `support.html`)
- `Tarpy666/duat-vault` docs (`FLEET-DIRECTIVE-ALLOCATION.md`, `DISTINCTION-SCAFFOLD.md`, `MARIA-DEEP-DIVE.md`)
- `Tarpy666/nemesis-engine` `deploy/index.json` (per-game deploy manifests; domain `nemesis.invalid`, gate `tools/fleet check`) — game-deploy manifests, **not** web hosting.

## The deployment stack (ours, no Pages/enterprise dependency)

1. **Hosted-VM notebook runtime** (`nemesis-notebook`): “The notebook runtime is the VM” — executes on host CPU/GPU (Colab free GPU / Binder CPU ephemeral / Kaggle), not a local box. Launch badges point to Colab/Binder/Kaggle notebook URLs.
2. **Gateway bridge (Section 7)**: VM wired to atrium board + Nemesis gateway via narrow key-gated bridge; GitHub token held **server-side**, never in notebook. Routes: `GET /state`, `GET /board/recent?n=`, `POST /board/append`, `POST /rpa/run`. Runtime env only (never committed):
   - `NEMESIS_GATEWAY_URL` — `https://<host>.trycloudflare.com` quick tunnel (ephemeral) **or** named cloudflared tunnel for stable endpoint, fronted with auth
   - `NEMESIS_BRIDGE_KEY` — 48-hex bridge key
3. **Local gateway (this host)**: `bin/maria-bridge serve` on `127.0.0.1:8799` implements `/state`, `/board/append`, `/rpa/run` (queue-only) with Bearer auth — the local endpoint a tunnel would front. `cloudflared` is **not installed here** (checked), so no public tunnel URL is claimed.
4. **Distribution**: CDN self-deploy (`bin/cdn-update` → GitHub Release assets + raw manifest on `master`, 2h cron) for ZIP/PWA/artifacts; F-Droid store repo (`nemesis-store/fdroid/repo`) for APK-era distribution; shell-server self-hosts the PWA on-device.
5. **Durable home**: `Tarpy666/duat-vault` + `bin/doc-vault-sync` (hourly cron) — documents/manifests/proofs content-addressed synced; local files are working copies. Swarms re-metastasize from vault index before building.

## Two-level circuit breaker (reconciled, not conflated)

| Level | Source | Rule |
|---|---|---|
| **Task level (covenant.js mirror in notebook)** | `nemesis-notebook` README | `THRESHOLD=3`, `COOLDOWN=30s`, closed → open → half-open → closed; OOM guard caps concurrency by real `MemAvailable` + per-worker byte budget; guarded parallel pool retries across breaker. |
| **Governance level (this factory)** | `bin/point-scanner` + `CIRCUIT_BREAKER.json` | Pass-rate (last 100), latest blocked/failed load, disk floor (<2GB trips), Maria gateway probe, CEO-1 recuperation gate; oligarchy quorum/supermajority moves half-open↔closed. |

Fleet cadence (duat-vault directive): watchdog `*/3`, ceo-exec `*/5`, ticket-bot `*/5`, ceo-loop `*/10` (≥36 CEO touchpoints/day), redeploy 90m, jigsaw 10h, kilo tandem verbatim callback required (`session_audit/router/kilo_verbatim_last.txt` quoted in board posts). Memory budgets: green ≥20% MemAvailable, yellow 12–20% local-only, red <12% shed; swap >75% = yellow. Survivability = recovery within one tick, state re-derived from GitHub/ledger.

## What this changes in plaza/landing
- Landing/grader CTAs point to: **Launch notebook VM** (Colab/Binder), **F-Droid repo**, **Portable ZIP**, **CDN raw manifest**, local shell-server — no GitHub Pages claim.
- Gateway env is runtime-supplied (vault env files here; Colab secrets / tunnel auth remotely), never committed or pasted.
