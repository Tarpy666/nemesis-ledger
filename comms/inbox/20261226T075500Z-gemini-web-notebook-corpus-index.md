ID: AUX-20261226-GEMINI-001
Timestamp (UTC): 2026-12-26T07:55:00Z
System/Interface: gemini-web
Operator: Tarpy666
Target: NOTEBOOK-CORPUS / CONVERSATION_SOURCE_MANIFEST
Disposition: synthesis + index
Confidence: high for titles/doc IDs/mappings as reported; hash/local path UNVERIFIED_IN_RAG

Evidence & Hash Boundary (per IDENTIFICATION/README):
- Notebook container: notebooks/713118d2-e120-4bd7-9cc0-2ef88b37d20e ("Didactic decomposition of 3D spatial environments through analog input devices")
- Cryptographic hash & local path status: NotebookLM RAG exposes titles/internal doc headers/chunk text but NOT raw bytes/SHA-256/local filesystem paths. `source_sha256` and `local_repo_path` remain UNVERIFIED_IN_RAG until executor hashes original files.
- No secrets/private payloads.

Complete Gemini Notebook Corpus Index (NB-0001..NB-0011):

| Manifest ID | Exact Notebook Source Title | Internal Doc ID / Date | Mapped Project / Paper IDs | Source Hash & Local Path Status | Core Contents (indexed) |
|---|---|---|---|---|---|
| NB-0001 | Cerberus Harness Protocol | CERBERUS-HARNESS-SPEC (Notebook + Swarm) | PROJ-CERBERUS-HYDRA-TARTARUS | sha256: UNVERIFIED_IN_RAG; path: notebooklm://713118d2.../Cerberus-Harness-Protocol | gatekeeper ingest|run|gate|ship; tartarus.db WAL; cp -al sandboxes (RLIMIT_AS=1280M); Gate 01-04; immortal_supervisor.py (MemAvailable < 350 MB) |
| NB-0002 | Unified System Architecture | SPEC-MASTER-2026-12-16 (2026-12-16) | PAPER-PRESSURE-TRANSPORT, PAPER-EXNIHILO-COSMOLOGY, PAPER-AI-RHETORICAL-DISTINCTION, PROJ-BIOPOLYMER | sha256: UNVERIFIED_IN_RAG; path: notebooklm://713118d2.../Unified-System-Architecture | WP-01..WP-05 synthesis into AXIOM-01..AXIOM-08 (token-economy, inverted epistemic hierarchy, scalar vacuum, aperture relativity, Odu 2^8 stoichiometry, Magic Conch topology) |
| NB-0003 | Nemesis Autonomous HUD | NEMESIS-HUD-STX-SPEC | PROJ-NEMESIS, PROJ-MARIA, PROJ-NMS-TERRA, PROJ-CERBERUS-HYDRA-TARTARUS | sha256: UNVERIFIED_IN_RAG; path: notebooklm://713118d2.../Nemesis-Autonomous-HUD | .stx Lisp/LaTeX/BibTeX/MD amalgamation (Lil Luci Ra); Styx (tmux/pty/ttyd/WebGPU/WASM); Tartarus (Atrium/Aperture); Maat; Duat; Ajna; RA-Lilapepctos (Pixels STL + Ghidra MCP port-injection); 50+ embedded CLIs; Sketchfab .GLB asset pointers |
| NB-0004 | Substrate Wish Protocol | SBWM-v1.0 | PROJ-BIOPOLYMER, PROJ-NMS-TERRA, PROJ-DJINN, PROJ-ASSET-CONVEYOR | sha256: UNVERIFIED_IN_RAG; path: notebooklm://713118d2.../Substrate-Wish-Protocol | 4-stage Wish->Decompose->Transmute->Solidify; RA-Lilapepctos feedstock (CNC + Cross-Linked Lignin); mass-conservation law; Pixels STL slicing |
| NB-0005 | Spatial State Memory | SPATIAL-STATE-MEMORY-WP | PAPER-SPATIAL-STATE | sha256: UNVERIFIED_IN_RAG; path: notebooklm://713118d2.../Spatial-State-Memory | 5x5 kernel-balanced ASCII glyph matrices; 7-D ASCII-HSL state tensors; 12-turn hidden-variable Battleship 0-drift empirical proof |
| NB-0006 | ASCII-HSL Mesh | ASCII-HSL-MESH-SPEC | PAPER-SPATIAL-STATE, PROJ-BAYESIAN-ASCII | sha256: UNVERIFIED_IN_RAG; path: notebooklm://713118d2.../ASCII-HSL-Mesh | deterministic glyph-to-voxel and HSL color/elevation encoding for zero-drift 3D mesh reconstruction and Luanti/Minetest terrain synthesis |
| NB-0007 | Project Paprika | .paprika (DC_Mini_Persona_And_Execution_Harness) | PROJ-VOIDSCRIPT, PROJ-BAYESIAN-ASCII | sha256: UNVERIFIED_IN_RAG; path: notebooklm://713118d2.../Project-Paprika | cognitive/aesthetic synthesis; hard bans on closing filler; ASCII Kitty/Sanrio Kaomoji/Void Script typography rules |
| NB-0008 | Cognitive_Architecture_Hacker_Hunter_Presentation-v2.pptx | HACKER-HUNTER-MASTER-V2 | PAPER-GAME-DECOMPOSITION, PROJ-3A | sha256: UNVERIFIED_IN_RAG; path: notebooklm://713118d2.../Cognitive_Architecture_Hacker_Hunter_Presentation-v2.pptx | zero-crutch 3D spatial decomposition across 5872+ verified matches (R6S 3368 80H/30V; MHUR 2504 500%/500%); Predictive 3D Choreography; Hit-Reset-Rotate |
| NB-0009 | Ultra_Rumble_Competency_Master_White_Paper_v7.pdf | MHUR-COMPETENCY-S11-S20 (2026-11-11 patch logs) | PAPER-GAME-DECOMPOSITION, PROJ-3A | sha256: UNVERIFIED_IN_RAG; path: notebooklm://713118d2.../Ultra_Rumble_Competency_Master_White_Paper_v7.pdf | MHUR competency/benchmarks (500% V/H calibration, broken-B Xbox invariant, Season 19/20 frame/damage math) |
| NB-0010 | Live-Service Collapse | LIVE-SERVICE-COLLAPSE-AUDIT (2026-11-11) | PAPER-GAME-DECOMPOSITION, PROJ-3A | sha256: UNVERIFIED_IN_RAG; path: notebooklm://713118d2.../Live-Service-Collapse | post-2012 live-service attrition audit; Corporate Top-k Truncation; Dual-Threshold Cognitive Restraint (FCR vs FR) |
| NB-0011 | Bikini Bottom AI Topology | BIKINI-BOTTOM-TOPOLOGY-WP05 | PAPER-AI-RHETORICAL-DISTINCTION, PROJ-TEMPERANCE | sha256: UNVERIFIED_IN_RAG; path: notebooklm://713118d2.../Bikini-Bottom-AI-Topology | containment dome analysis (Krusty Krab RLHF wrapper vs Chum Bucket raw compute), Magic Conch pull-string oracle, biosphere/solar supremacy |

Machine-readable JSON export included in source message (manifest_batch NOTEBOOK-CORPUS-GEMINI-20261226). Executor must backfill sha256/local_path from local source files only.
