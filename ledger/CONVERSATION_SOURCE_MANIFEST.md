# Conversation / Source Manifest

Canonical index connecting conversation IDs, notebook IDs, source hashes, repository paths, decisions, and recovery status. Public-safe (no secrets/private payloads).

| id | conversation_id | notebook_id | source_hash | repository_paths | decisions | recovery_status | proof |
|---|---|---|---|---|---|---|---|
| CSM-0001 | chatgpt-web:unknown |  | sha256:dca90e146005ccb7c8d652aff91a3735213796b862842ed1a7833d2e158093db | nemesis-ledger/comms/webui/20261225T000000Z-chatgpt-web-architecture-review.md; nemesis-ledger/comms/webui/20261225T000000Z-chatgpt-web-architecture-review-v2.md | AUX-20261225-CHATGPT-001 accepted as architecture review; comms dirs normalized; biome/proof schemas added; status/validation/disposition separated | captured | git:9fa0267,git:27b8e37 |
| CSM-0002 | opencode:ses_d878ab0feffecEGgHjqtCQR0cy |  |  | nemesis-ledger/README.md; nemesis-ledger/docs/; nemesis-ledger/ledger/; nemesis-ledger/comms/ | make all repos private; create sole public nemesis-ledger; publish scaffold/integration/ledgers; ingest AUX-001 | active | git:f821c7d,git:43a5f12,git:9fa0267,git:27b8e37,git:6fe4bf1 |