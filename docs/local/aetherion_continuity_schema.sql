PRAGMA journal_mode=WAL;
PRAGMA synchronous=NORMAL;
PRAGMA foreign_keys=ON;

CREATE TABLE IF NOT EXISTS tasks (
  task_id TEXT PRIMARY KEY,
  parent_directive_id TEXT,
  created_utc TEXT NOT NULL,
  objective TEXT NOT NULL,
  input_sha256 TEXT,
  destination_plane TEXT,
  state TEXT NOT NULL CHECK (state IN ('QUEUED','ACCEPTED','EXECUTING','EXECUTED_UNVERIFIED','VERIFIED_COMPLETE','REJECTED','FAILED_RETRYABLE','FAILED_TERMINAL','QUARANTINED')),
  accepted_at_utc TEXT,
  executed_at_utc TEXT,
  succeeded_at_utc TEXT,
  verified_complete_at_utc TEXT,
  verifying_receipt_id TEXT,
  retry_count INTEGER NOT NULL DEFAULT 0,
  max_retries INTEGER NOT NULL DEFAULT 2,
  last_error TEXT,
  contract_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS checkpoints (
  checkpoint_id TEXT PRIMARY KEY,
  task_id TEXT NOT NULL REFERENCES tasks(task_id),
  created_utc TEXT NOT NULL,
  last_completed_step TEXT NOT NULL,
  resumable INTEGER NOT NULL DEFAULT 1,
  state_json TEXT
);

CREATE TABLE IF NOT EXISTS receipts (
  receipt_id TEXT PRIMARY KEY,
  task_id TEXT NOT NULL REFERENCES tasks(task_id),
  created_utc TEXT NOT NULL,
  kind TEXT NOT NULL,
  artifact_sha256 TEXT NOT NULL,
  verdict TEXT NOT NULL CHECK (verdict IN ('pass','fail')),
  receipt_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS manifest_entries (
  manifest_id TEXT PRIMARY KEY,
  source_kind TEXT NOT NULL,
  source_id TEXT NOT NULL,
  source_hash TEXT,
  repository_path TEXT,
  validation_state TEXT NOT NULL DEFAULT 'unverified' CHECK (validation_state IN ('unverified','validated-claim','conflict','executor-proof')),
  status TEXT,
  receipt_id TEXT,
  created_utc TEXT NOT NULL,
  notes TEXT
);
CREATE INDEX IF NOT EXISTS idx_tasks_state ON tasks(state);
CREATE INDEX IF NOT EXISTS idx_receipts_task ON receipts(task_id);
CREATE UNIQUE INDEX IF NOT EXISTS idx_manifest_source ON manifest_entries(source_kind, source_id);
