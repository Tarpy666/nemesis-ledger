# Checklist Standard (permanent)

## Rule
- Every AI agent execution MUST produce a checklist addendum (iterative, per execution).
- Each addendum records: agent, title, interval (start..end UTC), WO, ticket, receipt, allocation (if applicable), and markers.
- Every marker is explicit: `filled` or `not_filled` with evidence.
- Score is computed from markers: `score = filled / total * 100` (also store filled/not_filled/total).
- Addendums are append-only in `session_audit/checklists/ledger.jsonl`; rendered report in `CEO_EXECUTION_ADDENDUMS.md` (or per-run report).
- No self-certification: terminal WO completion still requires verified ticket exit + receipt delivery/read-back.

## Tool
`bin/checklist-ledger add <file.json>` appends scored addendum.
`bin/checklist-ledger render --out <report.md>` renders ledger.

## Required marker schema
```json
{"agent":"...","title":"...","interval":"START..END","wo":"...","ticket":"...","receipt":"...","allocation":{"compute_pct":0,"memory_pct":0},
 "markers":[{"name":"...","status":"filled|not_filled","evidence":"..."}]}
```

## Templates
- `session_audit/checklists/GHIDRA_STATIC_TAGGING_CHECKLIST.md` (Ghidra static-tagging & mechanic-extraction template; per-target execution must be scored against it).
