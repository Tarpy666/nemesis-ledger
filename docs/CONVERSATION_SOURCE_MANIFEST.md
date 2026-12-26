# Conversation / Source Manifest

Purpose: canonical index connecting **conversation IDs, notebook IDs, source hashes, repository paths, decisions, and recovery status**.

## Schema (`ledger/CONVERSATION_SOURCE_MANIFEST.json`)
- `id` (CSM-####)
- `conversation_id` (system: id/unknown)
- `notebook_id` (optional)
- `source_hash` (sha256 of source payload or pointer; never the secret itself)
- `repository_paths` (paths/artifacts)
- `decisions` (what was decided)
- `recovery_status` (`captured|active|partial|recovered|lost|quarantined`)
- `proof` (git/RCPT/link id)

## Rules
- Public-safe only; no tokens, private payloads, or personal data.
- Every imported web/legacy conversation gets a CSM row + a comms report.
- Decisions must point to repo paths or proof IDs.
