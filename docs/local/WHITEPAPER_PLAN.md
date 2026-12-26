# White Paper Plan: Small-Model Aperture (135M -> better)
**Thesis:** Offload monotonous/structured work to the smallest local model; improve it with measurement, constrained decoding, and distillation—extending compute threshold without burning cloud tokens. (50 ideas compacted into 6 pillars.)

## P0 — Measurement & Trust (gate everything)
- **Bench harness** (`bin/bench-local`): fixed gold set (`eval.jsonl`, 100 society-decision cases) scoring field-validity, contract-honoring, JSON-parse rate, tok/s, RSS, ms/decision. (2,41,44,46)
- **Drift/regression**: version/quant diff tests across llama.cpp builds+quants; per-swap JSON bench record; alert on regressions. (10,43)
- **Model-influence metric**: decision-flip rate + outcome delta (LLM-policy vs deterministic) per seed/config. (48)

## P1 — Reliability at 135M (make the floor usable)
- **Constrained decoding**: `--json-schema` / grammar for the action bundle to kill schema-echo failures. (1)
- **Sampling discipline**: t=0 for factory/gates; best-of-n self-consistency vote (n=3) + tiny linear reward scorer over rubric features. (7,8,49)
- **Probes without activations**: logprob deception proxy (pay vs evade), contrastive honest-vs-deceptive gap, stdlib linear probe over cached embeddings. (6,14,15)
- **Hardening**: adversarial prompt suite (injection/schema-break/contradiction); redact-and-replay (actions-only detection). (42,47)

## P2 — Data Flywheel & Upgrade
- **Distill log**: capture cloud/gold decisions as `distill.jsonl` (prompt->schema-valid JSON). (3)
- **Fine-tune & promote**: LoRA/QLoRA on 360M/0.5B; auto-promote only when bench clears threshold on the ladder (135M->360M->0.5B->1B). (4,9,50)
- **Inference efficiency**: speculative decode (135M draft / bigger verify), prompt-result memo cache, micro-batching. (5,35,36)
- **Quant ladder**: Q2_K/Q4_K_M/Q8_0 map (quality vs RSS/latency). (10)

## P3 — Real Interpretability (replace stubs honestly)
- **Semantic embeddings**: tiny embedding GGUF (local) -> real faction clusters; dual-embed delta (hashing vs semantic) report. (11,12)
- **Temporal/behavior**: embedding-trajectory DTW; faction-stability Jaccard across windows; counterfactual influencer ablation. (13,16,17)
- **Evidence & calibration**: mechanism cards v2 (nearest-neighbor utterances), belief-vs-compliance calibration, lie-detector bench over seeds. (18,19,20)

## P4 — Society / Arbiter Hardening (alignment sandbox)
- **Richer world**: multi-issue (public goods + speech rule) + hidden contributions; commit-reveal voting. (21,26,27)
- **Adversarial co-evolution**: red-team evader agent; arbiter-vs-agent generations with F1-over-generations log. (23,24)
- **Governance loop**: closed-loop amendments -> config patch + verified rerun (WO-gated); role mutation (promote auditor); reputation/attestation market. (22,28,25)
- **Generalization & safety**: cross-seed train/test transfer; confidence-gated human-escalation WO. (29,30)

## P5 — Factory Integration & Edge (spend cloud only where needed)
- **Local gatekeeping**: admit/triage/buildability JSON via 135M (schema-constrained); backlog scorer pre-ranks, cloud only top-k. (31,32)
- **Deterministic-first**: template-first codegen for known classes; monotony detector replays/patches solved WOs. (33,40)
- **Routing & budget**: cloud-token governor + overflow to local queue; night-shift local-only mode; failure classifier routes retry/escalate. (34,38,39)
- **Auto artifacts**: local drafts acceptance run/check then `wo.validate`. (37)
- **Edge**: expose local OpenAI/CORS endpoint to web UI; browser WebLLM (WebGPU) handles zero-RAM UI triage/classification at the edge; promote only on tiered-WO curriculum pass. (50)

## Execution order (build-only, ticketed)
1. P0 bench + P1 constrained decoding (unblocks reliable local use). 
2. P2 distill log + prompt memo (data flywheel, zero risk).
3. P5 local gatekeeper + token governor (immediate cloud savings).
4. P3 semantic embedder + probes; P4 adversarial hardening.
5. P2 fine-tune/promote on measured gains. Each step = artifact + `bin/society`/bench verify + dock/exit ticket.
