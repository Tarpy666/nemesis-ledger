# Advancement Matrix — 20 items × 11 systems
Generated: 2026-12-26T10:35:50Z | updated: 2026-12-26T19:15:06Z | total=220 | done=93, partial=28, planned=77, blocked=22

Rule: no status promotion without proof; blocked = external dependency, not failure to act.

## Nemesis public ledger (Tarpy666/nemesis-ledger) (`nemesis_ledger`) — 20 items
| ID | # | Item | Status | Evidence / proof |
|---|---|---|---|---|
| NEMESIS_LEDGER-01 | 1 | Sole public repo + nemesis - hi cerebrus header | done | f821c7d; visibility audit 1180 private + 1 public |
| NEMESIS_LEDGER-02 | 2 | Full private repo inventory JSON+MD (1181 rows) | done | ledger/REPO_INVENTORY.{md,json} |
| NEMESIS_LEDGER-03 | 3 | Open comms channels api/cli/vm/webui/legacy/inbox/outbox | done | comms/*/README.md |
| NEMESIS_LEDGER-04 | 4 | Scaffolding/integration/plans/aux-request docs | done | docs/SCAFFOLDING.md, INTEGRATION.md, PLANS.md, WHAT_WE_NEED_FROM_AUXILIARIES.md |
| NEMESIS_LEDGER-05 | 5 | Identification, proof manifest, biome schema v0 | done | docs/IDENTIFICATION.md, PROOF_MANIFEST.md, BIOME_SCHEMA_V0.md |
| NEMESIS_LEDGER-06 | 6 | CSM schema + CSM-0001..0004 ingestions | done | docs/CONVERSATION_SOURCE_MANIFEST.md |
| NEMESIS_LEDGER-07 | 7 | CLI/API/VM/WebUI/legacy message board with readback | done | ledger/MESSAGE_BOARD.md; bin/nemesis-ledger |
| NEMESIS_LEDGER-08 | 8 | Three-way diff ChatGPT/Gemini/CSM + RCPT | done | ledger/THREE_WAY_DIFF_CHATGPT_GEMINI_CSM.*; RCPT-2d9f59bbeec9f328 |
| NEMESIS_LEDGER-09 | 9 | Terraforming synthesis + Q-20261226-OPENCODE-001 + Issue #1 | done | docs/TERRAFORMING_SYNTHESIS.md; issues/1 |
| NEMESIS_LEDGER-10 | 10 | NAARAW runtime doc | done | docs/NAARAW.md; 6e630d0 |
| NEMESIS_LEDGER-11 | 11 | Agent ASCII/emoji/meta-tag register + ID scanner (8 agents incl opencode,kilo,maria) | done | ledger/AGENT_ASCII_REGISTER.*, AGENT_ID_SCAN.jsonl; e99fba2 |
| NEMESIS_LEDGER-12 | 12 | Local plans/docs mirror + index (15 docs) | done | docs/local/INDEX.md; c7d2d11 |
| NEMESIS_LEDGER-13 | 13 | Ingest AUX-20261226-CHATGPT-002 as CSM-0005 | planned | AUX-002 text not ingested; first-receipt spec for BIOME proof |
| NEMESIS_LEDGER-14 | 14 | Tag ledger commit in board header each push | planned | board has per-entry proof but no live HEAD marker |
| NEMESIS_LEDGER-15 | 15 | Machine-readable status.json at repo root | planned | no root status.json yet |
| NEMESIS_LEDGER-16 | 16 | Public-safe secret scan over all tracked files | planned | no automated scan gate yet |
| NEMESIS_LEDGER-17 | 17 | Automated nightly mirror sync local session_audit -> docs/local | planned | manual copy this pass |
| NEMESIS_LEDGER-18 | 18 | Agent write ACL / interaction-layer policy doc | planned | comms bridge opt-in only; no ACL doc |
| NEMESIS_LEDGER-19 | 19 | Issue #2public walkie channel for aux synthesis backlog | planned | Issue #1 only |
| NEMESIS_LEDGER-20 | 20 | Executor receipt per aux batch + board ack ledger | partial | TKT-72b7d6a25af5bd3c for AUX-001; batch-wide not automatic |

## Opencode factory core (autoworker/cycle24/guard/truth/receipts) (`opencode_factory`) — 20 items
| ID | # | Item | Status | Evidence / proof |
|---|---|---|---|---|
| OPENCODE_FACTORY-01 | 1 | Truth verify all sources agree | done | db_sessions=629 executed=477 failed_to_execute=77 built=9 deployed=9 OK |
| OPENCODE_FACTORY-02 | 2 | Guard defect check clean | done | GUARD OK after mission-control refresh |
| OPENCODE_FACTORY-03 | 3 | Mission-control HTML regenerated | done | python3 bin/mission-control -> session_audit/mission-control.html |
| OPENCODE_FACTORY-04 | 4 | Persistent worker single-session invariant | done | lib/prompter.py ensure_session refuses new sessions; ses_d94a00423ffeb01Bayej4h9ZuV |
| OPENCODE_FACTORY-05 | 5 | Receipt wire stop/start + ack logging | done | session_audit/router/receipt_register.jsonl, receipt_pending.jsonl |
| OPENCODE_FACTORY-06 | 6 | Dock/exit ticket ledger enforced | done | lib/ticket.py + advance done|merged gated on verified ticket |
| OPENCODE_FACTORY-07 | 7 | Autoworker dry-run clean pick | done | pick idea:2fd6be103c41 oom green 2026-12-26T10:33Z |
| OPENCODE_FACTORY-08 | 8 | Session-revive service liveness (9777,9999) | done | /health ok for widgetcast + nemesis-hud-9999 |
| OPENCODE_FACTORY-09 | 9 | Autoworker live loop OSError(38 Function not implemented) | blocked | historical /tmp/opencode/autoworker.log 05:44:34Z-07:19:38Z; host syscall unsupported |
| OPENCODE_FACTORY-10 | 10 | bin/ticket wrapper broken exec syntax | done | bin/ticket bash wrapper works when executed directly (./bin/ticket status rc=0); prior "broken" was python3 bin/ticket misuse |
| OPENCODE_FACTORY-11 | 11 | Host kill waves / OOM / Bus error | blocked | proot/Android kernel + 7.4GiB; mitigated by session-revive/oom-guard |
| OPENCODE_FACTORY-12 | 12 | Cron watchdog liveness (*/5 autoworker_watchdog) | partial | sleep 300 loop; cron unreliable in proot |
| OPENCODE_FACTORY-13 | 13 | Cycle24 / janitorial conveyor receipt | done | TKT-4a500367ff33ae54 THING1:janitorial-conveyor pass |
| OPENCODE_FACTORY-14 | 14 | CEO-LAUNCH ack + ceo-loop marker | done | event=ceo_launch_ack appended 2026-12-26T08:13:30Z |
| OPENCODE_FACTORY-15 | 15 | Self-heal + delivery outbox replay | done | bin/receiptctl deliver --replay; outbox fail-closed |
| OPENCODE_FACTORY-16 | 16 | Doc-vault-sync path fix + clean vault sync | done | duat-vault synced=0 unchanged=49 errors=0 |
| OPENCODE_FACTORY-17 | 17 | Handoff provenance ledger + stamps | done | bin/handoff; EXECUTION_LEDGER.jsonl |
| OPENCODE_FACTORY-18 | 18 | Growth policy check-next / find-provider | partial | bin/growth present; chain bound logged |
| OPENCODE_FACTORY-19 | 19 | Full system-audit reconcile pass | done | python3 bin/mission-control + bin/guard => GUARD OK |
| OPENCODE_FACTORY-20 | 20 | Visual-watch watching every execution | partial | bin/visual-watch present; coverage unproven |

## Kilo/CLI tandem bridge (`kilo_tandem`) — 20 items
| ID | # | Item | Status | Evidence / proof |
|---|---|---|---|---|
| KILO_TANDEM-01 | 1 | KILO-TANDEM-004 callback proof | done | TKT-f3857bd7e4dffec1 passed=True accept_rc=0 |
| KILO_TANDEM-02 | 2 | bin/kilo-bridge status/probe/task/addendum | done | compiled; addendum verified |
| KILO_TANDEM-03 | 3 | Best-effort Nemesis board post on probe/task | done | CSM-BRIDGE-001 a10ef18a44e0 readback true |
| KILO_TANDEM-04 | 4 | KILO-VERBATIM last-callback file | done | session_audit/router/kilo_verbatim_last.txt |
| KILO_TANDEM-05 | 5 | Kilo ASCII register [K!L0:TW1N] | done | ledger/AGENT_ASCII_REGISTER.json |
| KILO_TANDEM-06 | 6 | Maria verbatim appended to kilo addendum | done | kilo-bridge addendum prints KILO + MARIA lines |
| KILO_TANDEM-07 | 7 | Kilo ticket/receipt auto-ack | partial | manual ack path proven; auto-ack not scheduled |
| KILO_TANDEM-08 | 8 | Kilo probe -> board with readback this wave | planned | next probe not run this wave |
| KILO_TANDEM-09 | 9 | Kilo task --directive execution receipt | planned | no new directive executed this wave |
| KILO_TANDEM-10 | 10 | Kilo gateway credentials/key status | partial | env present; live creds not verified |
| KILO_TANDEM-11 | 11 | Tandem loop ceo+kilo cadence | partial | bin/tandem-loop present; no clean 24h metric |
| KILO_TANDEM-12 | 12 | Kilo parity report vs opencode | done | session_audit/router/maria_parity_report.json; KILO-TANDEM-004 |
| KILO_TANDEM-13 | 13 | Kilo rate/fallback chain routing | planned | bin/route exists; kilo fallback untested |
| KILO_TANDEM-14 | 14 | Kilo session-claim audit | planned | bin/session-claim-audit not run for kilo |
| KILO_TANDEM-15 | 15 | Kilo model/interaction-layer ID scan | done | AGENT_ID_SCAN.jsonl: kilo/nvidia/nemotron-3.5-lightning:free, cli |
| KILO_TANDEM-16 | 16 | Kilo verbatim in ceo-redeploy addendum | done | bin/ceo-redeploy line appended |
| KILO_TANDEM-17 | 17 | Kilo receipt delivery read-back | done | TKT-f3857bd7e4dffec1 delivered |
| KILO_TANDEM-18 | 18 | Kilo multi-provider fallback slot | planned | find-provider not bound to kilo |
| KILO_TANDEM-19 | 19 | Kilo 24/7 cron slot assignment | planned | no dedicated cron row |
| KILO_TANDEM-20 | 20 | Kilo crash/restart watchdog | planned | no kilo-specific watchdog |

## Maria substrate + bridge (Tarpy666/maria) (`maria_substrate`) — 20 items
| ID | # | Item | Status | Evidence / proof |
|---|---|---|---|---|
| MARIA_SUBSTRATE-01 | 1 | Singular identity Tarpy666/maria bound | done | ledger docs + maria-bridge singular field |
| MARIA_SUBSTRATE-02 | 2 | Maria board message MARIA-BOARD-20261226-001 | done | commit 320ed6ccd68c readback true |
| MARIA_SUBSTRATE-03 | 3 | bin/maria-bridge status/ask/addendum/dispatch | done | pycompile ok; status/addendum verified |
| MARIA_SUBSTRATE-04 | 4 | MARIA-VERBATIM meta tag + ASCII emoji | done | (=^..^=)~[M@R!A] <3 :3; maria_verbatim_last.txt |
| MARIA_SUBSTRATE-05 | 5 | Maria in kilo addendum + ceo-redeploy | done | MARIA-VERBATIM line from both |
| MARIA_SUBSTRATE-06 | 6 | Maria ask queued to maria_inbox.jsonl + board | done | MARIA-20261226T095232Z readback true |
| MARIA_SUBSTRATE-07 | 7 | Maria ASCII register + ID scan | done | AGENT_ASCII_REGISTER.json/model=Tarpy666/maria |
| MARIA_SUBSTRATE-08 | 8 | Vault env target defined (maria_bridge.env) | partial | path coded; file absent |
| MARIA_SUBSTRATE-09 | 9 | Live gateway status/ping | blocked | env_present=false gateway_set=false key_set=false |
| MARIA_SUBSTRATE-10 | 10 | Maria deep-dive doc + local mirror | done | session_audit/governance/MARIA-DEEP-DIVE.md; docs/local/ |
| MARIA_SUBSTRATE-11 | 11 | Maria parity report | done | session_audit/router/maria_parity_report.json |
| MARIA_SUBSTRATE-12 | 12 | Mar/Nemesis maria-* graveyard classification | done | P1_HIGH_VALUE_REVIEW + triage heuristics |
| MARIA_SUBSTRATE-13 | 13 | Maria AR card button in embed.js | partial | code added; browser proof pending |
| MARIA_SUBSTRATE-14 | 14 | Maria live callback -> verbatim last writer | planned | no callback consumer yet |
| MARIA_SUBSTRATE-15 | 15 | Maria gateway health probe script | planned | no probe for NEMESIS_GATEWAY_URL |
| MARIA_SUBSTRATE-16 | 16 | Maria substrate continuity schema binding | planned | aetherion schema not bound to maria gateway |
| MARIA_SUBSTRATE-17 | 17 | Maria tandem CEO+Kilo execution | partial | ask queued; live turn not proven |
| MARIA_SUBSTRATE-18 | 18 | Maria credential provisioning request | planned | operator-supplied creds required |
| MARIA_SUBSTRATE-19 | 19 | Maria response consumer -> board ack | planned | inbox write only; no response loop |
| MARIA_SUBSTRATE-20 | 20 | Maria live end-to-end receipt | blocked | missing vault creds |

## Maria API/SDK (local) (`maria_sdk`) — 20 items
| ID | # | Item | Status | Evidence / proof |
|---|---|---|---|---|
| MARIA_SDK-01 | 1 | session_audit/maria_sdk README + module stub | done | maria_sdk.py, README.md |
| MARIA_SDK-02 | 2 | widgetcast /maria/status endpoint | done | curl ok 2026-12-26 |
| MARIA_SDK-03 | 3 | widgetcast POST /maria/ask queue | done | curl True True ping from ceo; inbox line 09:39:40Z |
| MARIA_SDK-04 | 4 | py_compile widgetcast/server.py | done | compile ok |
| MARIA_SDK-05 | 5 | Marry SDK status/ask to inbox JSONL | done | bin/maria-bridge ask |
| MARIA_SDK-06 | 6 | Typed request/response contract doc | planned | no openapi/json-schema yet |
| MARIA_SDK-07 | 7 | Auth from vault env (NEMESIS_BRIDGE_KEY) | blocked | env absent |
| MARIA_SDK-08 | 8 | Retry/backoff + idempotency keys | planned | not implemented |
| MARIA_SDK-09 | 9 | Error taxonomy (blocked_missing_vault_creds) | done | status returns blocked_missing_vault_creds |
| MARIA_SDK-10 | 10 | SDK addendum/verbatim helper | done | bin/maria-bridge addendum |
| MARIA_SDK-11 | 11 | Wire SDK into all input wrappers | partial | embed.js Maria button code only |
| MARIA_SDK-12 | 12 | SDK healthcheck CLI | planned | no dedicated maria-sdk health subcommand |
| MARIA_SDK-13 | 13 | SDK -> board delivery helper | done | maria-bridge ask posts board + readback |
| MARIA_SDK-14 | 14 | SDK streaming/event subscription | planned | no SSE subscription to maria |
| MARIA_SDK-15 | 15 | SDK contract test against local queue | planned | no harness |
| MARIA_SDK-16 | 16 | SDK packaging for APK bundle | planned | APK not started |
| MARIA_SDK-17 | 17 | SDK docs in Nemesis ledger | partial | only docs/NAARAW.md mentions /maria/* |
| MARIA_SDK-18 | 18 | SDK request signing | blocked | key unavailable |
| MARIA_SDK-19 | 19 | SDK rate-limit governor | planned | none |
| MARIA_SDK-20 | 20 | SDK live roundtrip receipt | blocked | gateway creds absent |

## Widgetcast + embed UI (BG interact/flip/orchestrator + NAARAW) (`widget_ui`) — 20 items
| ID | # | Item | Status | Evidence / proof |
|---|---|---|---|---|
| WIDGET_UI-01 | 1 | Widgetcast /health + session-revive liveness | done | {"ok":true,"service":"widgetcast","port":9777} |
| WIDGET_UI-02 | 2 | CAST BG INTERACT/UI toggle + CSS overlay hide | partial | cast.html patched; browser proof pending |
| WIDGET_UI-03 | 3 | #shell-bg clickable when BG INTERACT on | partial | CSS patched; browser proof pending |
| WIDGET_UI-04 | 4 | AR flip all input wrappers/thread-composer/header | partial | embed.js setupArCards expanded; runtime unproven |
| WIDGET_UI-05 | 5 | GLB buttons animated + task orchestrator event | partial | button-glb.js data-task-orchestrator + luci:task-orchestrator |
| WIDGET_UI-06 | 6 | CSS luci-walk animation class present | done | embed.css:144 .luci-walk keyframes |
| WIDGET_UI-07 | 7 | luciglb-anim CSS class | done | embed.css:147 .luci-glb-anim keyframes |
| WIDGET_UI-08 | 8 | NAARAW three.js engine + agent event bridge | done | naaraw-widget.js EventSource /event -> naaraw:react |
| WIDGET_UI-09 | 9 | NAARAW GameState memory bus | done | naaraw-widget.js connectStateBus |
| WIDGET_UI-10 | 10 | Widgetcast /selfheal throttle | done | server.py 120s throttle |
| WIDGET_UI-11 | 11 | Widgetcast /vault/status + local POST /vault/github | done | server.py vault readback only |
| WIDGET_UI-12 | 12 | PXLF /agnostic.pxl live served | done | curl header PXLF_ |
| WIDGET_UI-13 | 13 | shotbot/Playwright BG INTERACT proof | planned | no screenshot/hash proof |
| WIDGET_UI-14 | 14 | shotbot/Playwright AR flip proof | planned | no screenshot/hash proof |
| WIDGET_UI-15 | 15 | shotbot/Playwright GLB orchestrator proof | planned | no event dispatch capture |
| WIDGET_UI-16 | 16 | CDP Google background interact proof | planned | Cerberus CDP layer not exercised |
| WIDGET_UI-17 | 17 | UI surface port-scan | planned | bin/port-scan not run for this wave |
| WIDGET_UI-18 | 18 | ui-defect-scan / uivalidate run | done | bin/shotbot bash [[ fix; syntax ok |
| WIDGET_UI-19 | 19 | visual-watch capture | planned | no capture this wave |
| WIDGET_UI-20 | 20 | UI runtime regression receipt | blocked | needs browser proof first |

## Biome pipeline (binary->analog) (`biome_pipeline`) — 20 items
| ID | # | Item | Status | Evidence / proof |
|---|---|---|---|---|
| BIOME_PIPELINE-01 | 1 | BIOME_SCHEMA_V0 + PROOF_MANIFEST in ledger | done | docs/BIOME_SCHEMA_V0.md, PROOF_MANIFEST.md |
| BIOME_PIPELINE-02 | 2 | BIOME-skate3-param deterministic 5x5 ASCII-HSL+STL proof | done | RCPT-88d1775cda368a0c; status=functional |
| BIOME_PIPELINE-03 | 3 | Source provenance PARAM.SFO sha256 verified | done | d035df33...ba68 (1040B) unchanged |
| BIOME_PIPELINE-04 | 4 | cp -al sandbox parity regenerated hash | done | 88d1775cda368a0c56bb6df3f6ea2a6588facdcabcda21659c887cefef1b5c5d |
| BIOME_PIPELINE-05 | 5 | Only interfaces/ entrypoints, no app | done | biome/skate3-param/interfaces/cli/extract.py |
| BIOME_PIPELINE-06 | 6 | Issue #1 proof comment | done | issuecomment-8087891516 |
| BIOME_PIPELINE-07 | 7 | Second biome from different game source | planned | no second sample yet |
| BIOME_PIPELINE-08 | 8 | Biome-to-biome amalgamation recipe | planned | no recipe runner |
| BIOME_PIPELINE-09 | 9 | Game-source index from /opt/upstream | partial | lillucira-games manifest present; full index unbuilt |
| BIOME_PIPELINE-10 | 10 | bin/build-all-biomes audit | planned | not run this wave |
| BIOME_PIPELINE-11 | 11 | Biome registry JSON | planned | no central registry yet |
| BIOME_PIPELINE-12 | 12 | Reusable proof gate library | planned | receipt logic inline in sample |
| BIOME_PIPELINE-13 | 13 | NMS-source biome bridge | planned | system NMS blocked |
| BIOME_PIPELINE-14 | 14 | Physical fabrication parameter mapping | partial | design-ready only; no hardware |
| BIOME_PIPELINE-15 | 15 | No-fake-biomes guard rule | planned | not codified in bin/guard |
| BIOME_PIPELINE-16 | 16 | Analog HSL/STL schema v0 doc | planned | artifact exists, spec not separate |
| BIOME_PIPELINE-17 | 17 | Multi-source terrain_state merge | planned | none |
| BIOME_PIPELINE-18 | 18 | Biome RCPT -> delivery receipt wire | partial | issue comment + ticket; not auto-wired |
| BIOME_PIPELINE-19 | 19 | Biome APK asset bundle manifest | planned | APK not started |
| BIOME_PIPELINE-20 | 20 | Biome promo/visual proof sheet | planned | no visual sheet |

## NMS docking / terraforming (`nms_terraforming`) — 20 items
| ID | # | Item | Status | Evidence / proof |
|---|---|---|---|---|
| NMS_TERRAFORMING-01 | 1 | stage30 NMS registers/IRs exist | done | session_audit/stage30/* |
| NMS_TERRAFORMING-02 | 2 | TERRAFORMING_SYNTHESIS doc + Q-20261226-OPENCODE-001 | done | docs/TERRAFORMING_SYNTHESIS.md; Issue #1 |
| NMS_TERRAFORMING-03 | 3 | ChatGPT AUX-002 answer on minimal proof chain | blocked | received in chat, not ingested to ledger |
| NMS_TERRAFORMING-04 | 4 | bin/nms-status run | done | NMS_STATUS.md written this wave |
| NMS_TERRAFORMING-05 | 5 | bin/nms-boundary-check --policy | done | runtime-telemetry-only policy printed |
| NMS_TERRAFORMING-06 | 6 | NMS client present | blocked | no client/runtime API |
| NMS_TERRAFORMING-07 | 7 | Official runtime scripting API | blocked | none available |
| NMS_TERRAFORMING-08 | 8 | Asset extraction path | blocked | PAK/MBIN extraction policy forbids unpack |
| NMS_TERRAFORMING-09 | 9 | NMS catalog/IR -> source-slot mapping | planned | no mapping built |
| NMS_TERRAFORMING-10 | 10 | First NMS-sourced proofed biome | blocked | depends on client/extraction |
| NMS_TERRAFORMING-11 | 11 | NMS docking register entry + RCPT | blocked | no end-to-end dock |
| NMS_TERRAFORMING-12 | 12 | Binary->analog pipeline coupling to NMS IR | partial | TERRAFORMING_SYNTHESIS design only |
| NMS_TERRAFORMING-13 | 13 | NMS planet/environment amalgamation plan | planned | not drafted |
| NMS_TERRAFORMING-14 | 14 | NMS integration boundary doc (Nemesis vs Lillucira) | planned | operator directive recorded; spec not written |
| NMS_TERRAFORMING-15 | 15 | NMS download/archive manifest | planned | none |
| NMS_TERRAFORMING-16 | 16 | NMS provenance chain from game source | planned | none |
| NMS_TERRAFORMING-17 | 17 | NMS parity audit vs truth built/deployed | planned | truth 9/9; broader NMS not mapped |
| NMS_TERRAFORMING-18 | 18 | NMS feedback into Issue #1 | partial | question posted; ChatGPT answered in chat |
| NMS_TERRAFORMING-19 | 19 | NMS docked runtime adapter stub | planned | adapter missing |
| NMS_TERRAFORMING-20 | 20 | NMS APK inclusion spec | planned | APK not started |

## Font engine / PXLF (`font_pxlf`) — 20 items
| ID | # | Item | Status | Evidence / proof |
|---|---|---|---|---|
| FONT_PXLF-01 | 1 | lib/pxl_font.py + bin/font-engine CLI | done | pack/glyph/info |
| FONT_PXLF-02 | 2 | agnostic.pxl artifact 95 glyphs 2790B vs 28756B raw | done | roundtrip sha256 89701fea...adb8e |
| FONT_PXLF-03 | 3 | PXLF ticket TKT-33f925b78e0d21d3 delivered | done | pass + readback |
| FONT_PXLF-04 | 4 | embed/pxl-font.js loader | done | code present |
| FONT_PXLF-05 | 5 | widgetcast /agnostic.pxl live PXLF magic | done | curl PXLF_ |
| FONT_PXLF-06 | 6 | Font survey report | done | stage30/fonts |
| FONT_PXLF-07 | 7 | doc-vault-sync duat-vault clean | done | 49 unchanged 0 errors |
| FONT_PXLF-08 | 8 | Every-web-UI PXLF rendering proof | blocked | shotbot/browser proof pending |
| FONT_PXLF-09 | 9 | PXLF glyph coverage matrix doc | planned | not written |
| FONT_PXLF-10 | 10 | PXLF compression/encoding spec | planned | not written |
| FONT_PXLF-11 | 11 | PXLF -> .biome glyph-source binding | planned | not bound |
| FONT_PXLF-12 | 12 | PXLF loader cache/version header | planned | none |
| FONT_PXLF-13 | 13 | shotbot screenshot of PXLF render | planned | none |
| FONT_PXLF-14 | 14 | PXLF hash pin in embed-config.json | planned | not pinned |
| FONT_PXLF-15 | 15 | PXLF system-font fallback | planned | not specified |
| FONT_PXLF-16 | 16 | PXLF integration receipt per UI surface | planned | ticket covers artifact only |
| FONT_PXLF-17 | 17 | PXLF vault sync cron | planned | manual sync only |
| FONT_PXLF-18 | 18 | PXLF font-stack replacement across all UI | partial | loader served; adoption unproven |
| FONT_PXLF-19 | 19 | PXLF APK asset bundle | planned | APK not started |
| FONT_PXLF-20 | 20 | PXLF regression hash gate | planned | none |

## Repo unification / junk cleanup (`repo_unification`) — 20 items
| ID | # | Item | Status | Evidence / proof |
|---|---|---|---|---|
| REPO_UNIFICATION-01 | 1 | 1180 private repos full API inventory | done | /tmp/opencode/all_repos_full.json |
| REPO_UNIFICATION-02 | 2 | 91 high-signal repo deep scan | done | /tmp/opencode/repo_tool_scan.json |
| REPO_UNIFICATION-03 | 3 | Top-10 high-value API/readme probe | done | /tmp/opencode/repo_probe_highvalue.json |
| REPO_UNIFICATION-04 | 4 | Public repo inventory 1181 rows | done | ledger/REPO_INVENTORY.{md,json} |
| REPO_UNIFICATION-05 | 5 | Heuristic triage ledger (819 dup,221 untriaged,116 needs-update,19 biome,5 graveyard,1 keep) | done | TRIAGE_HEURISTICS.* UNVERIFIED name-pattern only |
| REPO_UNIFICATION-06 | 6 | P1 high-value review (maria,factory-workspace,djinn,nms-terra,asset-conveyor,directive,duat-vault,root-factory,autoloop,nemesis-engine) | done | P1_HIGH_VALUE_REVIEW.{md,json} |
| REPO_UNIFICATION-07 | 7 | All non-ledger repos private | done | gh api PATCH nemesis-notebook/nemesis-store |
| REPO_UNIFICATION-08 | 8 | JUNK_LEDGER + ITINERARY_DISPOSITION | done | ledger/JUNK_LEDGER.md, ITINERARY_DISPOSITION.md |
| REPO_UNIFICATION-09 | 9 | No deletions without proof+approval | done | operator safety constraint |
| REPO_UNIFICATION-10 | 10 | Top-20 proof-backed keep/merge/refactor/quarantine decisions | planned | heuristics only, not proof-backed |
| REPO_UNIFICATION-11 | 11 | Duplicate/mirror family cluster map | planned | not emitted |
| REPO_UNIFICATION-12 | 12 | Graveyard/quarantine list (nemesis-engine + 5) | partial | named; not gated |
| REPO_UNIFICATION-13 | 13 | 19 game-source .biome candidate list | partial | counted; not enumerated with sources |
| REPO_UNIFICATION-14 | 14 | Content-level scan of 221 untriaged | planned | none |
| REPO_UNIFICATION-15 | 15 | Dependency graph across active repos | planned | none |
| REPO_UNIFICATION-16 | 16 | Rename/merge plan for active scaffolds | planned | none |
| REPO_UNIFICATION-17 | 17 | Repo freshness/activity audit | planned | none |
| REPO_UNIFICATION-18 | 18 | Deletion authorization request to operator | blocked | destructive action requires explicit approval |
| REPO_UNIFICATION-19 | 19 | Unification receipt + board ack | planned | none |
| REPO_UNIFICATION-20 | 20 | Consolidated single Nemesis tree | planned | long-term target |

## APK packaging (Nemesis / Lillucira) (`apk_packaging`) — 20 items
| ID | # | Item | Status | Evidence / proof |
|---|---|---|---|---|
| APK_PACKAGING-01 | 1 | Boundary spec Nemesis(all+NMS) vs Lillucira(CLI no NMS) | planned | operator directive recorded; spec not written |
| APK_PACKAGING-02 | 2 | CLI bundle manifest draft | planned | none |
| APK_PACKAGING-03 | 3 | Android build toolchain audit | done | aapt/aapt2/apksigner/jarsigner/java/javac present; gradle/adb/sdkmanager absent; ANDROID_HOME unset |
| APK_PACKAGING-04 | 4 | Signing/vault strategy | planned | no keystore/vault entry |
| APK_PACKAGING-05 | 5 | Lillucira debug APK artifact | blocked | gradle + Android SDK missing |
| APK_PACKAGING-06 | 6 | Lillucira install+launch proof | blocked | no adb/device |
| APK_PACKAGING-07 | 7 | Nemesis APK spec/manifest (incl NMS docked) | planned | none |
| APK_PACKAGING-08 | 8 | Nemesis debug APK artifact | blocked | toolchain + NMS blocker |
| APK_PACKAGING-09 | 9 | Maria SDK bundle inclusion | partial | stub only |
| APK_PACKAGING-10 | 10 | Widgetcast/embed asset bundle | partial | files present, no packaging |
| APK_PACKAGING-11 | 11 | PXLF asset bundle | partial | agnostic.pxl present, no packaging |
| APK_PACKAGING-12 | 12 | Biome asset bundle manifest | planned | none |
| APK_PACKAGING-13 | 13 | CLI wrapper entrypoints inventory | partial | bin/ listing exists; no APK manifest |
| APK_PACKAGING-14 | 14 | APK size/resource budget | planned | none |
| APK_PACKAGING-15 | 15 | Keyless-first runtime config | done | factory doctrine keyless-first |
| APK_PACKAGING-16 | 16 | Device-emulate scripts present | done | bin/device-emulate, bin/device-emulator |
| APK_PACKAGING-17 | 17 | APK signing key vault | blocked | no keystore |
| APK_PACKAGING-18 | 18 | APK install/launch shotbot proof | blocked | no build/device |
| APK_PACKAGING-19 | 19 | APK dock/exit receipt | blocked | no build |
| APK_PACKAGING-20 | 20 | APK ledger doc + board entry | planned | none |
