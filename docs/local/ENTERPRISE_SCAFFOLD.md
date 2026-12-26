# Enterprise Scaffold (pre-go-live) — principality & distinction

## Principality
- **Dock → Route → Build → Verify → Deliver → Receipt.** (execution truth, not narration)
- **Customer-owned rails.** We route/execute/prove; customer brings keys/accounts/consent; we never act-for-customer on payouts.
- **Never-stall.** 429/free-max/model-down => classify, group-cooldown, route next model/CLI, attenuate (preserve deliverable+acceptance), local deterministic fallback, keepalive/advance.
- **Value-floor.** Prefer actions yielding >= $0.01 user value (cost-save/asset/time-saved/consented cash rail) with evidence ledger.

## What exists (evidence)
- Capacity/policy router: `lib/router.py`, `lib/policy_router.py`, `bin/route`, `bin/policy`, `session_audit/router/{slots,policy}.json`
- Execution loop: `lib/prompter.py:route_inject`, `bin/cycle24`, `bin/autoworker`, `lib/selfheal.py` (local/bash invariant)
- Proof/audit: `lib/ticket.py` (dock/exit), `bin/receiptctl` (read-back delivery), `bin/truth` (DB truth)
- Value/consent scaffold: `bin/ubi`, `session_audit/router/ubi_{rails,consent,ledger}.json` (no payout connectors)

## Gaps (go-live blockers)
- Multi-tenant isolation + BYOK/secret vault + RBAC/audit scopes
- Partner/customer auth, consent UI/OAuth, revocation
- Connector adapters + webhooks + reconciliation/idempotency
- Admin/partner dashboards, metering/billing, SLAs/observability
- Compliance/ToS/data-handling packaging per rail

## Product surfaces (scaffold)
| Surface | Purpose | Core modules |
|---|---|---|
| Admin Dashboard | operate fleet | tenants, slots/health, cooldowns, policy, tickets/receipts, drift, cost/value, incidents |
| Partner Onboarding | bring partner/customer live | invite->verify->workspace->BYOK/CLI->slot probe->policy pick->consent scope->first verified build |
| Integration Console | whitelist + logistics | connector catalog, scopes, webhooks, secrets, rate/quotas, data map, test+replay |
| Builder Studio | compose/deliver | app/web/SaaS/AI-tool scaffolds, widgets, deploy targets, acceptance gates |

## Whitelist -> integration -> logistics -> build (pipeline)
1. **Whitelist**: tenant/partner/domain/app allowlist, scopes, data classes, egress rules.
2. **Connector**: auth (OAuth/API key/local CLI), capability manifest, probe, health.
3. **Logistics**: queue/route/cooldown/budget/idempotency/retry/webhook/reconcile.
4. **Compose**: select scaffold + widgets + model/CLI slot + policy.
5. **Build/Deploy**: generate artifact/app/page/service -> acceptance -> ticket/receipt.
6. **Observe**: truth, cost, value, drift, rollback.

## Service automation (composite scaffoldings; widget-backed)
| Service | Auto output (deliverable) | Widget/scaffold |
|---|---|---|
| Research decomposition | brief.json + source/evidence map | ResearchBoard + EvidenceTable |
| Analysis / bullets | analysis.md (findings/risks/actions) | InsightCards + RiskList |
| 5-min elevator speech | talk-track.md + 5-min script | PitchTimer + SlideOutline |
| Slides | slides.md/html deck artifact | DeckBuilder widget |
| Itinerized plan | plan.json (milestones/owners/ETA) | Timeline/Gantt widget |
| Business page | page.html/md + CTA | PageComposer widget |
| Extension/app/SaaS/AI tool | repo scaffold + acceptance + deploy manifest | TemplatePicker + DeployCard |

All outputs = artifact + acceptance + ticket/receipt (no research-only terminal state).

## Motif / rebranding (auxiliaries)
- **Foundry** (platform/control plane) — builds & proves.
- **Dockyard** (ingress/egress) — dock/exit tickets, delivery.
- **Conveyor** (router/queue) — slots, cooldown, fallback, keepalive.
- **Switchboard** (integrations) — connectors, whitelist, webhooks.
- **Ledger** (truth/value) — receipts, DB truth, UBI/value evidence.
- **Workbench** (builder) — pages/apps/SaaS/AI tools/widgets.
Naming rule: industrial, auditable, no "magic AI" claims; every name maps to a verifiable mechanism.

## Competitors (little scaffoldings) -> auxiliarize/adapt
| Class | Examples | They have (small scaffold) | We adapt as auxiliary (our distinction) |
|---|---|---|---|
| Admin/dashboard | Retool, Refine, Appsmith, AdminJS | CRUD admin scaffolds | Admin = control plane over *router/tickets/slots/policy/value* (not just CRUD) |
| Partner/onboarding | PartnerStack, WorkSpan, Allbound, Crossbeam | partner portals/workflows | Onboarding = BYOK+slot-probe+policy+consent+first-verified-build |
| Integration/iPaaS | Zapier, Make, n8n, Tray | connectors + workflows | Switchboard = whitelisted connector manifest + cooldown/retry/reconcile + evidence |
| App/web builders | Vercel templates, v0, Replit, Bolt, Lovable | app/page starters | Workbench templates but gated by acceptance+tickets+deploy receipt |
| AI tool builders | Stack AI, Dust, Lindy | agent/tool scaffolds | Tools run through Conveyor policy (fallback/attenuate/keepalive) |
| Docs/slides/pages | Notion/Coda, Gamma/Tome, Typedream | page/deck templates | Page/Deck widgets emit verifiable artifacts (md/html/json) + receipt |

Adopt the "small scaffold" UX; differentiate on **verified execution + routing + evidence + consented value**.

## Interactive widget system (cross-surface)
- Widgets: SlotPicker, PolicySwitch, CooldownMeter, TaskQueue, TicketReceipt, EvidenceTable, ValueMeter, ConsentGate, ConnectorCard, TemplatePicker, DeckBuilder, PageComposer, Timeline.
- Contract: `widget` emits {input, action, artifact, acceptance, evidence} -> Conveyor executes -> Dockyard receipts.
- Same widget renders in Admin / Partner Onboarding / Workbench; state from Ledger/Truth (no mock state).
