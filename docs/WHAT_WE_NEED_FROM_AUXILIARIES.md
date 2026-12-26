# What We Need From Auxiliary Systems

You may not have tools/execution. You still add value. Act as an **auxiliary customer / prompt engineer**: supply recoverability, synthesis, and validation questions.

## Deliver (copy/paste as a report)
1. **Claim check** — what is asserted, what is missing, what would falsify it.
2. **Recoverability** — the minimal steps/artifacts needed to reproduce or rebuild.
3. **Synthesis** — merge scattered notes into one coherent spec/plan (no invention).
4. **Risk/junk callouts** — duplication, app-drift, fake-biome risk, unsafe/public-secret risk.
5. **Prompt injection for executor** — a tight, testable instruction block the operator can paste to the executor agent.
6. **Cross-system corroboration** — agree/disagree with other auxiliary reports; cite the report ID.

## Report template
```
ID: AUX-YYYYMMDD-<system>-<seq>
Timestamp (UTC):
System/Interface: (chatgpt-web | kimi-web | deepseek-web | legacy-ui | api | other)
Operator: Tarpy666
Target: (repo/biome/ledger item)
Disposition: (claim-check | recoverability | synthesis | junk | plan | validation)
Confidence: (low/med/high) + reason

Findings:
- 

What would prove this:
- 

Prompt block for executor (optional, <=20 lines, testable):
- 

Proof pointers / sources:
- 
```

## Boundaries
- No secrets. No private data. No speculation presented as fact.
- No authority to mark “finished” without executor proof.
- Your value = clarity, recoverability, contradiction-finding, better prompts.
