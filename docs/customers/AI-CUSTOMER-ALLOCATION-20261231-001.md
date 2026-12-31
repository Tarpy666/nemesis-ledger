# AI Customer Allocation Report

- customer_id: `CUST-AI-CHATGPT-001`
- request_id: `AI-CUSTOMER-ALLOCATION-20261231-001`
- receipt/ticket: `TKT-51b61e4cd4548e74`
- timestamp: 2026-12-31T14:48:23Z
- verification_status: {"artifact_urls_tested": true, "all_artifact_urls_http_200_or_302": true, "apk_verified": false, "apk_blocker_documented": true, "no_credentials_exposed": true, "resumable_by_ledger": true}

## Availability (actual)
- registered slots: 48; by status: {'available': 19, 'disabled': 4, 'standby': 22, 'key_optional': 3}
- executable now (available+keyless): 18
- task-capable available+keyless: 10
- externally reachable raw manifest: https://raw.githubusercontent.com/Tarpy666/nemesis-ledger/master/cdn/cdn-manifest.json (HTTP 200)

## APK / blocker
- apk_status: blocked-toolchain (NOT downloadable; no verified APK published)
- cause: Android toolchain missing on host; APK not fabricated
- missing: android.jar (SDK platform 29 / stub jar), dx/d8/r8 dex compiler, gradle, adb, offline Capacitor/Bubblewrap install not performed
- remediation:
  - Install android-platform-29 (provides android.jar + platform resources) and Android build-tools 29.0.3 (dx/d8).
  - Run: cd /root/.opencode/session_audit/lillucira/staged && sh build.sh
  - Validate: apksigner verify lillucira.apk && aapt dump badging lillucira.apk
  - Copy lillucira.apk to /root/.opencode/session_audit/lillucira/lillucira.apk and run bin/cdn-update to publish verified APK (manifest apk_status becomes ready).
  - Alternative: Capacitor/Bubblewrap release path on network-enabled host per BUILD.md.

## Artifacts (tested URLs + hashes)
- nemesis-nms.tar.gz | build_seq=9 | size=150998 | sha256=607373e505a6709fa03cec69ec75c3b0d9538f629b77440ef5147bc6613baad2 | http=200 | https://github.com/Tarpy666/nemesis-ledger/releases/download/lillucira-nms-v1/nemesis-nms.tar.gz
- lillucira-bundle.tar.gz | build_seq=9 | size=14298778 | sha256=e9547f7038265cc3c63718062194d94248d0697b7ab63a9bdfc98d871477ef96 | http=200 | https://github.com/Tarpy666/nemesis-ledger/releases/download/lillucira-nms-v1/lillucira-bundle.tar.gz
- tri-calc-engine.tar.gz | build_seq=9 | size=7231 | sha256=fe0ba2e75cccd1daa21f5faa545fdf5670d155c868211830538e6f447e85c499 | http=200 | https://github.com/Tarpy666/nemesis-ledger/releases/download/lillucira-nms-v1/tri-calc-engine.tar.gz
- freebuff-scaffold.tar.gz | build_seq=9 | size=120035 | sha256=cb29c6d66a9df14fbd9e0ad11bed33b722875df47c91da47c935204da8b92e4b | http=200 | https://github.com/Tarpy666/nemesis-ledger/releases/download/lillucira-nms-v1/freebuff-scaffold.tar.gz
- keyless.tar.gz | build_seq=9 | size=43261 | sha256=6759f4ad98180776bdc24cb9f3352f350d934b212833d43bc4865b60234a1159 | http=200 | https://github.com/Tarpy666/nemesis-ledger/releases/download/lillucira-nms-v1/keyless.tar.gz
- hexreg.tar.gz | build_seq=9 | size=77769 | sha256=c7ad5935852029f109620e9892361a9cacbe36d7fe91b2d22920875cac307599 | http=200 | https://github.com/Tarpy666/nemesis-ledger/releases/download/lillucira-nms-v1/hexreg.tar.gz
- tri-calc.html | build_seq=9 | size=16731 | sha256=576efe73e1ae9e643f8d62b48ddc0f1c0994c929592a39c18b9946fcd58580f0 | http=200 | https://github.com/Tarpy666/nemesis-ledger/releases/download/lillucira-nms-v1/tri-calc.html
- tri-calc-WHITEPAPER.md | build_seq=9 | size=7612 | sha256=86adfe83c568dc9f4c503d14bedf034c8a8ab7edef08f8bf57cae20ca4c865c1 | http=200 | https://github.com/Tarpy666/nemesis-ledger/releases/download/lillucira-nms-v1/tri-calc-WHITEPAPER.md
- tri-calc-OPCODE_SPEC.md | build_seq=9 | size=10649 | sha256=258e2e1a33a24f672106032921af875514dacef896bd285e920dd885664d02eb | http=200 | https://github.com/Tarpy666/nemesis-ledger/releases/download/lillucira-nms-v1/tri-calc-OPCODE_SPEC.md

## Routing
- selected_route: {"switchboard": "bin/one-click + lib/wo.py + bin/ticket + bin/receiptctl + lib/aperture/hatch/hexreg", "preferred_execution_lanes": ["local/bash", "opencode/big-pickle", "opencode/mimo-v2.6-flash-free", "opencode/hy4-flash-free", "opencode/nemotron-3.5-super-vl-free", "opencode/iceman-free", "opencode/nemotron-3.5-lightning-free", "opencode/muse-ember-1.1-free"], "fallback": ["local/bash", "local/python3"], "correlation": {"request_id": "AI-CUSTOMER-ALLOCATION-20261231-001", "ticket_id": "TKT-51b61e4cd4548e74"}}

## Resume
- Any authorized agent may resume by reading this JSON record + customer_ledger.jsonl + ticket/receipt refs; no original conversation required. No credentials exposed.
