# Communication Layers (scatter folders)

Use these folders to drop reports from disparate interfaces. Public-safe only.

- `comms/api/` — API-wrapper agent reports.
- `comms/cli/` — CLI executor receipts/summaries.
- `comms/vm/` — VM/runtime health/proof.
- `comms/webui/` — ChatGPT/Kimi/DeepSeek/other web UI reports.
- `comms/legacy/` — legacy UI / limited-interaction reports.
- `comms/inbox/` — unsorted intake.
- `comms/outbox/` — executor responses/prompts for operator to relay.

Naming: `YYYYMMDDTHHMMSSZ-<interface>-<agent>-<topic>.md`
