# Status Ledger (finished / functional / needs-fix / needs-update)

| id | utc | target | status | proof | source | notes |
|---|---|---|---|---|---|---|
| STAT-0001 | 2026-12-26T00:00:00Z | REPO-nemesis-ledger | functional | git commit on main | cli | public ledger/comms scaffold created |
| STAT-0002 | 2026-12-26T00:00:00Z | REPO-nemesis-notebook | needs-update | GitHub API visibility=private | cli | made private; pending unification/refactor |
| STAT-0003 | 2026-12-26T00:00:00Z | REPO-nemesis-store | needs-update | GitHub API visibility=private | cli | made private; pending unification/refactor |
| STAT-0004 | 2026-12-26T00:00:00Z | REPO-ALL-PRIVATE | planned | repo index | cli | full inventory/classification pending (junk vs functional) |
| STAT-0005 | 2026-12-26T00:00:00Z | REPO-nemesis-ledger/comms | functional | git commit (this push) | cli | comms dir mismatch resolved (api/cli/vm/webui/legacy present) |
| STAT-0006 | 2026-12-26T00:00:00Z | BIOME-SCHEMA-V0 | needs-update | docs/BIOME_SCHEMA_V0.md | cli | schema v0 drafted; needs executor+aux validation |
| STAT-0007 | 2026-12-26T00:00:00Z | PROOF-MANIFEST-V0 | needs-update | docs/PROOF_MANIFEST.md | cli | proof cardinality/identity drafted; needs validation |
| STAT-0008 | 2026-12-26T00:00:00Z | REPO-INVENTORY | functional | ledger/REPO_INVENTORY.md + repo_inventory.json | cli | authoritative metadata inventory generated (1181 rows) |
| STAT-0009 | 2026-12-26T00:00:00Z | CONVERSATION-SOURCE-MANIFEST | functional | ledger/CONVERSATION_SOURCE_MANIFEST.md + .json | cli | conversation/notebook/source/decision/recovery index added |
| STAT-0010 | 2026-12-26T00:00:00Z | P1-HIGH-VALUE-REVIEW | functional | ledger/P1_HIGH_VALUE_REVIEW.md + .json | cli | inspected 10 high-value repos via GitHub API/readme; classified (no deletions) |
| STAT-0011 | 2026-12-26T00:00:00Z | REPO-maria | needs-update | P1_HIGH_VALUE_REVIEW.md | cli | keep as singular substrate; refactor-to-biome binding pending proof |
| STAT-0012 | 2026-12-26T00:00:00Z | REPO-nemesis-engine | graveyard | P1_HIGH_VALUE_REVIEW.md + operator directive | cli | quarantined by disposition; mine only by proof |
| STAT-0013 | 2026-12-26T07:45:00Z | BIOME-skate3-param | functional | RCPT-88d1775cda368a0c (local biome/skate3-param/proofs) | cli | Minimal binary->analog proof: Skate3 PARAM.SFO sha256 verified, cp -al sandbox deterministic HSL+STL hash match, 5x5 parity+mass ok, no app entrypoints outside interfaces/. Design-ready, not physically validated. |
| STAT-0014 | 2026-12-26T07:52:00Z | AUX-20261226-CHATGPT-003 | unverified | comms/inbox/20261226T074500Z-chatgpt-web-cross-model-inventory-audit.md (sha256:811d225c93bee7e74f2c8d1070133bb0524ee6650446ecb1b3579628354d8861) | webui | Cross-model continuity audit ingested as auxiliary inventory only; no status promotion. Needs 3-way diff (ChatGPT vs Gemini notebook index vs CSM). |
| STAT-0015 | 2026-12-26T07:55:00Z | NOTEBOOK-CORPUS-GEMINI-20261226 | partial | ledger/NOTEBOOK_CORPUS_GEMINI_20261226.json (sha256:d313f2b4d7cc163386460050de4ab0d66298fa72aca6f19ee7d944acf7f414bb) | webui | Gemini notebook corpus indexed (NB-0001..NB-0011). sha256/local_path UNVERIFIED_IN_RAG; executor backfill needed. |
| STAT-0016 | 2026-12-26T07:56:00Z | THREE-WAY-DIFF-CHATGPT-GEMINI-CSM | functional | ledger/THREE_WAY_DIFF_CHATGPT_GEMINI_CSM.md (RCPT-2d9f59bbeec9f328 index receipt) | cli | 3-way diff emitted (new/matched/aliases/conflicts/unresolved). No status promotion. |
| STAT-0017 | 2027-01-02T15:25:05Z | CUST-AI-GEMINI-001 | functional | TKT-69d9269ee86f83f7; docs/customers/CUST-AI-GEMINI-001.contract.json; tartarus.db wal_checkpoint sha256 3b29fa0f0eb0a77706a54384f2c07a78da1a3370f985870066b2e9905c05dcb7 | cli | GEMINI_NODE customer intake (REF ab863bd) registered in nucleus alongside CUST-AI-CHATGPT-001; agent-api :9996 live via :6660/__node__/9996/ proxy; lease LEASE-24dc5253b2df active virtual; MCP schema published (transport=agent-api, native MCP not claimed live). |
