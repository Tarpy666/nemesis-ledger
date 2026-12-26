# Cross-Project Verification Matrix (evidence layer)

Generated: 2026-12-26T08:10:00Z | Rule: FUNCTIONAL = capability passed defined test at timestamp; not permanent.

| system_id | capability | test_command | expected | actual | receipt_id | utc | failure_class | regression |
|---|---|---|---|---|---|---|---|---|
| nemesis-ledger | board append + readback | `python3 bin/nemesis-ledger board --agent opencode --interface cli --id LEDGER-20261226-OP-001 --message ...` | `ok:true readback:true` | ok/readback true, commit `11e5c2bc7335` | RCPT-LEDGER-BOARD-11e5c2bc | 2026-12-26T08:06:18Z | none | no |
| nemesis-ledger | issue comment write | `gh issue comment 1 -R Tarpy666/nemesis-ledger --body ...` | URL returned | comment `8087935516` posted | RCPT-GH-ISSUE-1-8087935516 | 2026-12-26T07:56:xxZ | none | no |
| opencode-factory | truth verify | `python3 bin/truth verify` | sources agree | `db_sessions=629 executed=473 failed_to_execute=77 ... OK: all sources agree` | RCPT-TRUTH-20261226T0543Z | 2026-12-26T05:43:45Z | none | monitor |
| opencode-factory | guard | `python3 bin/guard` | GUARD OK | GUARD OK (last observed) | RCPT-GUARD-20261226 | 2026-12-26T05:35:xxZ | none | monitor |
| opencode-factory | autoworker tick | `tail /tmp/opencode/autoworker.log` | clean non-error tick | repeated `OSError(38,'Function not implemented')` (05:44:34Z,05:49:38Z) | FAIL-AUTOWORKER-OERR38 | 2026-12-26T05:49:38Z | env/runtime-compat | OPEN |
| kilo-tandem | tandem callback/proof | prior `bin/kilo-bridge` task/probe | passed callback | `KILO CALLBACK ticket=TKT-f3857bd7e4dffec1 wo=KILO-TANDEM-004 passed=True accept_rc=0` | TKT-f3857bd7e4dffec1 | 2026-12-26T05:23:xxZ | none | monitor |
| maria-bridge | gateway status | `python3 bin/maria-bridge status` (needs vault env) | ok/ping | BLOCKED: missing `session_audit/vault/maria_bridge.env` creds | BLOCK-MARIA-GATEWAY-CREDS | 2026-12-26T08:05:00Z | missing-secret/config | OPEN |
| maria-local-api | widgetcast stub endpoints | `curl http://127.0.0.1:9777/health` + `/maria/status` | JSON ok | health ok; maria status ok (`agent=maria queued api stub`) | RCPT-WIDGETCAST-HEALTH-20261226T0809Z | 2026-12-26T08:09:33Z | none | monitor |
| widgetcast-ui | BG INTERACT/flip/GLB dispatch | browser/shotbot interaction test (manual/Playwright) | overlays hide, #shell-bg clickable, AR flip on wrappers, `luci:task-orchestrator` event fires | NOT RUN (no browser proof in this pass) | UNVERIFIED-WIDGET-UI | 2026-12-26T08:10:00Z | unverified-runtime | OPEN |
| biome-pipeline | binary->analog deterministic proof | sandbox extract + hash/scan checks (`BIOME-skate3-param`) | regen==recorded, source unchanged, parity/mass ok, no app entrypoints outside interfaces | pass; `RCPT-88d1775cda368a0c` / 88d1775c... hash match | RCPT-88d1775cda368a0c | 2026-12-26T07:45:00Z | none | monitor |
| pxlf-font | pack/manifest | `bin/font-engine` build + manifest/hash | glyphs+sha present | 95 glyphs, 2790B, roundtrip true (`TKT-33f925b78e0d21d3`) | TKT-33f925b78e0d21d3 | 2026-12-26T05:3x:xxZ | integration-unverified | OPEN |
| apk-lillucira | debug build/install/launch | build pipeline (TBD) | signed/debug APK installs+launches; no NMS | NOT STARTED | UNVERIFIED-APK-LILLUCIRA | 2026-12-26T08:05:00Z | missing-toolchain/spec | OPEN |
| apk-nemesis | manifest/spec + build | build pipeline (TBD) | Nemesis APK spec incl. NMS+all CLIs; build proof | NOT STARTED | UNVERIFIED-APK-NEMESIS | 2026-12-26T08:05:00Z | missing-toolchain/spec | OPEN |

## Failure classes
- env/runtime-compat (e.g. OSError 38)
- resource/process supervision (OOM/kill-wave)
- invocation/interface (broken wrapper/contract)
- missing-secret/config
- unverified-runtime (code patched, no execution proof)
- missing-toolchain/spec
