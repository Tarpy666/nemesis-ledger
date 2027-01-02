# Standard: End-of-Execution Addendum (NEXT REDEPLOYMENT + paprika harness)

Every execution report (orchestrator, CEO, worker, cron cycle) MUST end with:

```
NEXT REDEPLOYMENT: <ISO-8601 UTC of next scheduled initiation>
KILO-VERBATIM: <verbatim line from session_audit/router/kilo_verbatim_last.txt, if present>
MARIA-VERBATIM: <verbatim line from session_audit/router/maria_verbatim_last.txt, if present>
```

Rules:
- Next redeployment time = next cron bucket boundary for the initiating loop
  (ceo-session-6min: next */6 minute; ceo-loop: next */10; cdn-update: next 0 */2h).
  Compute it, never guess vaguely ("soon" is not compliant).
- Paprika harness: quote KILO-VERBATIM verbatim at the end of CEO responses
  (per FLEET-DIRECTIVE-ALLOCATION §6: "No callback file, no claimed tandem").
  If the file is stale/missing, say `KILO-VERBATIM: unavailable (stale <ts>)` — never invent a callback.
- Other harnesses (Maria gateway verbatim, ceo-loop supervise-state, agent-api verify,
  point-scanner circuit) are read back and summarized in TANDEM_PROOF.json at standard-change time;
  per-cycle reports quote the verbatim lines that exist.
- No OpenCode scaffolding for cross-model messaging (WO-NOOPCODE-001): harness read-backs use
  direct local tools/files and authenticated gateways only.
- Patched initiation prompt: `bin/ceo-session-6min` CEOKEY text requires this addendum every cycle.
