Global Update Protocol — Nemesis/Lillucira CDN

Stable Endpoints
========================================
- Raw manifest URL: https://raw.githubusercontent.com/Tarpy666/nemesis-ledger/master/cdn/cdn-manifest.json
- Release tag URL: https://github.com/Tarpy666/nemesis-ledger/releases/tag/lillucira-nms-v1

Client Algorithm
========================================
- Poll raw manifest at startup + every 6h (cron 0 */6 * * *)
- Compare build_seq + per-artifact sha256
- If build_seq or any sha differ, download changed artifacts from release URLs
- Verify sha256 + size of each downloaded artifact
- Atomic swap: stage new artifacts to temp dir, then rename into place
- Keep previous build artifacts for rollback (re-download previous sha set from manifest 'previous')

Rollback
========================================
- SIMPLER honest protocol: rollback = set manifest channel pointer back
- Clients accept manifest 'previous' shas only if asset present on tag
- Full rollback requires re-running cdn-update from previous local state
- State this limitation plainly: assets on tag are clobbered per name,
  so rollback needs previous TAG; do not oversell rollback capability

Producer Rule
========================================
- Any model/lane: change artifacts -> run bin/cdn-update
- GitHub raw manifest + release assets update globally within the run
- Cron 0 */6 * * * does it automatically every 6h

Artifact Registry Table
========================================
| Name | Sha256 | Size | Download URL |
|------|--------|------|-------------|

_Artifacts listed above are from the previous manifest; current run adds new entries_
