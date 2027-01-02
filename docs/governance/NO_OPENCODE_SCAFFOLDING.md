# Ban: No OpenCode Scaffolding for Cross-Model Messaging/Execution (operator directive 2027-01-02)

## Rule
- The orchestrator must **not** message OpenCode entirely.
- The orchestrator must **not** use OpenCode as CLI scaffolding to message or execute any model — including `opencode run`, unitary-model dispatch via OpenCode, and keyless shims that internally exec OpenCode.
- This applies especially when the orchestrator itself runs inside OpenCode: being OpenCode does not license using OpenCode as the messaging/execution substrate for other models.

## Allowed only: other composited CLI / accessible systems
- Maria gateway API (`127.0.0.1:8799`, authenticated, queue-only RPA)
- Agent API HTTP/CLI (`127.0.0.1:8801`, authenticated, ticket-queue EXECUTE)
- GitHub via `gh` (repos, contents API, releases) — the durable distribution home
- Direct local deterministic tools (`bin/*`, python/node stdlib systems already in repo)
- Web search/research tools
- Source and extend **only** those scaffoldings. Do not source/extend OpenCode scaffolding for cross-model work.

## Scope clarification
- This pre-existing session/persona runs in OpenCode; the ban governs *scaffolding/messaging behavior from now on*, not retroactive existence of the session.
- Historical OpenCode-lane evidence remains in ledgers as history; it is not precedent for future dispatch.
- Deterministic local verifier/point-scanner functions remain the fallback when external systems are unavailable — they are local tools, not OpenCode model lanes.

## Enforcement
- Policy mirrored in `META_DIMENSIONAL_ONTOLOGY.json` (`messaging_policy.opencode_scaffolding_banned=true`).
- Any future cross-model message must name a non-OpenCode composited system + read-back proof, or it does not count as deployed/communicated.
