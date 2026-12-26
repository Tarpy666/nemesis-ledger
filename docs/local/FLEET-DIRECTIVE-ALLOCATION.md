# Fleet directive — allocation, survivability, CLI-first (2026-12-25)

Operator directive, executed continuously. Applies to every agent/swarm
in this factory. Targets the repeated failure: memory allocation on a
mobile device + per-agent survivability across the simulation platform.

## 1. GitHub is the durable home (nothing stays only local)

- Every document, manifest, proof, and binary allocation is synced to the
  documentary vault `Tarpy666/duat-vault` (bin/doc-vault-sync, content-
  addressed read-back). Local files are working copies, not the archive.
- Swarms re-metastasize from the vault: before building, read the vault
  manifest/index for prior scaffolding on the same distinction.
- If a repo is needed to avoid limiting execution, create/use it there —
  association names are free; durability is not negotiable.

## 2. CLI/subtools first, sessions last, reuse only

Dispatch order for every unit of work (enforced in cycle24 dispatch):
1. Deterministic local builders (idea-exec, cad-forge, accept commands).
2. Direct CLI executors in tandem (kilo-bridge tasks, maria CLI tools).
3. Persistent worker session — reuse only, never create new sessions
   without operator approval (NO_NEW_SESSIONS policy).
Deploying a fresh session to do a subtool's job is faked execution.

## 3. Memory allocation on mobile (7.5GB class device)

- Budgets from MemAvailable via oomguard: green ≥20% full dispatch;
  yellow 12–20% local/template only, no new heavy builds; red <12%
  shed: pause model dispatch, local-only, reap idle loops.
- One heavy process at a time beyond the resident stack (opencode web,
  widgetcast, HUD, shell, cron, autoworker loop, cerberus mesh).
- Swap is not memory: sustained swap >75% counts as yellow regardless
  of MemAvailable optics.
- Kill waves happen: survivability = recovery within one tick/ping
  (cron ensure in tick, watchdog, widget selfheal), not prevention
  theatre. Loops must restart clean and re-derive state from
  GitHub/ledger, never from process memory.

## 4. Documentation per distinction (automated)

For every distinction/association: plan scaffolding doc, competitor
note, self-deployment association, marketing/development/integration
notes live in the vault index (MANIFEST in duat-vault, maintained by
doc-vault-sync). Fleets/directives/automations already built are
backed up there before they are trusted locally.

## 5. Receipts return (no silent deployments)

Verified exit ⇒ delivered receipt ⇒ CEO-thread flag + register row
(lib/ticket_deliver._finish). Kilo/CLI tandem receipts flag with
worker=kilo-tandem. No receipt, no claim.

## 6. Cadence (2026-12-25 operator directive)

- CLI deployment ticks every 3-5 min (autoworker watchdog */3, ceo-exec
  */5, ticket-bot */5): subtools execute continuously, sessions last.
- CEO heartbeat markers every 10 min (ceo-loop */10, read-back verified):
  >=36 CEO touchpoints/day by construction (144/day).
- CEO redeploy audit every 90 min (hourly cron, self-throttled in
  bin/ceo-redeploy 90m-fix): reconcile + board post with counts.
- Jigsaw/CFO deep audit every 10 hours (bin/ceo-redeploy 10h-fix).
- Kilo tandem (management layer between CLI ticks and CEO audits):
  bin/kilo-bridge walkie callbacks on every probe/task. Kilo's latest
  callback is kept verbatim in session_audit/router/kilo_verbatim_last.txt
  and quoted at the end of CEO board posts (KILO-VERBATIM line) and CEO
  responses (paprika harness register) so the operator can see the
  execution twin called back. No callback file, no claimed tandem.
