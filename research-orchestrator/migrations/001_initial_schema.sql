-- Frontier Computational Research Orchestrator
-- PostgreSQL / Supabase Migration 001: Initial 24-Table Schema

CREATE TABLE IF NOT EXISTS research_projects (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    domain TEXT NOT NULL,
    objective TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'active',
    budget_limit_usd DOUBLE PRECISION NOT NULL DEFAULT 1.50,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS research_questions (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES research_projects(id) ON DELETE CASCADE,
    domain TEXT NOT NULL,
    question_text TEXT NOT NULL,
    formal_definition TEXT DEFAULT '',
    status TEXT NOT NULL DEFAULT 'queued',
    opportunity_score DOUBLE PRECISION,
    score_breakdown_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS swarm_definitions (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    swarm_type TEXT NOT NULL,
    description TEXT NOT NULL,
    config_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS swarm_runs (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES research_projects(id) ON DELETE CASCADE,
    question_id TEXT REFERENCES research_questions(id) ON DELETE SET NULL,
    swarm_name TEXT NOT NULL,
    swarm_type TEXT NOT NULL,
    provider TEXT NOT NULL,
    provider_run_id TEXT DEFAULT '',
    status TEXT NOT NULL DEFAULT 'pending',
    total_tokens INTEGER NOT NULL DEFAULT 0,
    cost_usd DOUBLE PRECISION NOT NULL DEFAULT 0.0,
    started_at TIMESTAMPTZ,
    completed_at TIMESTAMPTZ,
    error_message TEXT DEFAULT ''
);

CREATE TABLE IF NOT EXISTS agent_runs (
    id TEXT PRIMARY KEY,
    swarm_run_id TEXT NOT NULL REFERENCES swarm_runs(id) ON DELETE CASCADE,
    agent_name TEXT NOT NULL,
    model_name TEXT NOT NULL,
    role_tier TEXT NOT NULL DEFAULT 'medium',
    status TEXT NOT NULL DEFAULT 'completed',
    prompt_tokens INTEGER NOT NULL DEFAULT 0,
    completion_tokens INTEGER NOT NULL DEFAULT 0,
    cost_usd DOUBLE PRECISION NOT NULL DEFAULT 0.0,
    output_artifact_id TEXT DEFAULT '',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS tasks (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES research_projects(id) ON DELETE CASCADE,
    question_id TEXT REFERENCES research_questions(id) ON DELETE CASCADE,
    stage TEXT NOT NULL,
    task_type TEXT NOT NULL,
    idempotency_key TEXT NOT NULL UNIQUE,
    depends_on_json JSONB NOT NULL DEFAULT '[]'::jsonb,
    payload_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    checkpoint_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    status TEXT NOT NULL DEFAULT 'pending',
    attempts INTEGER NOT NULL DEFAULT 0,
    max_attempts INTEGER NOT NULL DEFAULT 3,
    last_error TEXT DEFAULT '',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS sources (
    id TEXT PRIMARY KEY,
    project_id TEXT REFERENCES research_projects(id) ON DELETE SET NULL,
    title TEXT NOT NULL,
    url TEXT NOT NULL,
    source_type TEXT NOT NULL DEFAULT 'paper',
    authors_json JSONB NOT NULL DEFAULT '[]'::jsonb,
    year INTEGER,
    doi_or_id TEXT DEFAULT '',
    verification_status TEXT NOT NULL DEFAULT 'cataloged',
    epistemic_status TEXT NOT NULL DEFAULT 'verified_observation',
    created_by TEXT NOT NULL,
    run_id TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (url)
);

CREATE TABLE IF NOT EXISTS datasets (
    id TEXT PRIMARY KEY,
    project_id TEXT REFERENCES research_projects(id) ON DELETE SET NULL,
    name TEXT NOT NULL UNIQUE,
    domain TEXT NOT NULL,
    url TEXT NOT NULL,
    license TEXT NOT NULL,
    access_method TEXT NOT NULL,
    estimated_size_mb DOUBLE PRECISION DEFAULT 0.0,
    sample_count INTEGER,
    limitations TEXT DEFAULT '',
    epistemic_status TEXT NOT NULL DEFAULT 'verified_observation',
    created_by TEXT NOT NULL,
    run_id TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS dataset_features (
    id TEXT PRIMARY KEY,
    dataset_id TEXT NOT NULL REFERENCES datasets(id) ON DELETE CASCADE,
    feature_name TEXT NOT NULL,
    dtype TEXT NOT NULL,
    unit TEXT DEFAULT '',
    role TEXT NOT NULL DEFAULT 'input',
    valid_range TEXT DEFAULT '',
    missing_rate DOUBLE PRECISION DEFAULT 0.0,
    description TEXT DEFAULT ''
);

CREATE TABLE IF NOT EXISTS claims (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES research_projects(id) ON DELETE CASCADE,
    question_id TEXT REFERENCES research_questions(id) ON DELETE SET NULL,
    statement TEXT NOT NULL,
    epistemic_status TEXT NOT NULL DEFAULT 'unverified_claim',
    confidence DOUBLE PRECISION NOT NULL DEFAULT 0.5,
    created_by TEXT NOT NULL,
    run_id TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS evidence (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES research_projects(id) ON DELETE CASCADE,
    claim_id TEXT REFERENCES claims(id) ON DELETE SET NULL,
    source_id TEXT REFERENCES sources(id) ON DELETE SET NULL,
    summary TEXT NOT NULL,
    stance TEXT NOT NULL DEFAULT 'supports',
    strength DOUBLE PRECISION NOT NULL DEFAULT 0.5,
    epistemic_status TEXT NOT NULL DEFAULT 'verified_observation',
    created_by TEXT NOT NULL,
    run_id TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS hypotheses (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES research_projects(id) ON DELETE CASCADE,
    question_id TEXT REFERENCES research_questions(id) ON DELETE SET NULL,
    title TEXT NOT NULL,
    statement TEXT NOT NULL,
    falsifiable_prediction TEXT NOT NULL,
    epistemic_status TEXT NOT NULL DEFAULT 'model_hypothesis',
    verification_status TEXT NOT NULL DEFAULT 'pending',
    confidence DOUBLE PRECISION NOT NULL DEFAULT 0.5,
    created_by TEXT NOT NULL,
    run_id TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS algorithms (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES research_projects(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    domain TEXT NOT NULL,
    complexity TEXT DEFAULT '',
    description TEXT NOT NULL,
    is_baseline BOOLEAN NOT NULL DEFAULT FALSE,
    created_by TEXT NOT NULL,
    run_id TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS mathematical_models (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES research_projects(id) ON DELETE CASCADE,
    hypothesis_id TEXT REFERENCES hypotheses(id) ON DELETE SET NULL,
    name TEXT NOT NULL,
    latex_formulation TEXT NOT NULL,
    assumptions_json JSONB NOT NULL DEFAULT '[]'::jsonb,
    variables_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_by TEXT NOT NULL,
    run_id TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS experiments (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES research_projects(id) ON DELETE CASCADE,
    question_id TEXT REFERENCES research_questions(id) ON DELETE SET NULL,
    hypothesis_id TEXT REFERENCES hypotheses(id) ON DELETE SET NULL,
    title TEXT NOT NULL,
    spec_json JSONB NOT NULL,
    status TEXT NOT NULL DEFAULT 'proposed',
    execution_approved BOOLEAN NOT NULL DEFAULT FALSE,
    estimated_cost_usd DOUBLE PRECISION NOT NULL DEFAULT 0.0,
    estimated_storage_mb DOUBLE PRECISION NOT NULL DEFAULT 0.0,
    created_by TEXT NOT NULL,
    run_id TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS experiment_runs (
    id TEXT PRIMARY KEY,
    experiment_id TEXT NOT NULL REFERENCES experiments(id) ON DELETE CASCADE,
    status TEXT NOT NULL DEFAULT 'queued',
    environment TEXT NOT NULL DEFAULT 'sandbox',
    metrics_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    artifact_id TEXT DEFAULT '',
    started_at TIMESTAMPTZ,
    completed_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS metrics (
    id TEXT PRIMARY KEY,
    experiment_id TEXT REFERENCES experiments(id) ON DELETE CASCADE,
    experiment_run_id TEXT REFERENCES experiment_runs(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    value DOUBLE PRECISION,
    unit TEXT DEFAULT '',
    is_baseline BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS limitations (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES research_projects(id) ON DELETE CASCADE,
    target_type TEXT NOT NULL,
    target_id TEXT NOT NULL,
    description TEXT NOT NULL,
    severity TEXT NOT NULL DEFAULT 'medium',
    created_by TEXT NOT NULL,
    run_id TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS research_gaps (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES research_projects(id) ON DELETE CASCADE,
    question_id TEXT REFERENCES research_questions(id) ON DELETE SET NULL,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    missing_variables_json JSONB NOT NULL DEFAULT '[]'::jsonb,
    expected_information_gain DOUBLE PRECISION NOT NULL DEFAULT 0.5,
    status TEXT NOT NULL DEFAULT 'open',
    created_by TEXT NOT NULL,
    run_id TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS relationships (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES research_projects(id) ON DELETE CASCADE,
    subject_id TEXT NOT NULL,
    subject_type TEXT NOT NULL,
    predicate TEXT NOT NULL,
    object_id TEXT NOT NULL,
    object_type TEXT NOT NULL,
    confidence DOUBLE PRECISION NOT NULL DEFAULT 0.8,
    evidence_ids_json JSONB NOT NULL DEFAULT '[]'::jsonb,
    created_by TEXT NOT NULL,
    run_id TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS artifacts (
    id TEXT PRIMARY KEY,
    project_id TEXT REFERENCES research_projects(id) ON DELETE SET NULL,
    sha256 TEXT NOT NULL UNIQUE,
    object_key TEXT NOT NULL,
    backend TEXT NOT NULL,
    content_type TEXT NOT NULL DEFAULT 'application/json',
    size_bytes BIGINT NOT NULL,
    metadata_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_by TEXT NOT NULL,
    run_id TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS budget_ledger (
    id TEXT PRIMARY KEY,
    project_id TEXT REFERENCES research_projects(id) ON DELETE SET NULL,
    swarm_run_id TEXT REFERENCES swarm_runs(id) ON DELETE SET NULL,
    provider TEXT NOT NULL,
    model_name TEXT NOT NULL,
    prompt_tokens INTEGER NOT NULL DEFAULT 0,
    completion_tokens INTEGER NOT NULL DEFAULT 0,
    cost_usd DOUBLE PRECISION NOT NULL DEFAULT 0.0,
    entry_type TEXT NOT NULL DEFAULT 'inference',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS quarantine_records (
    id TEXT PRIMARY KEY,
    swarm_run_id TEXT,
    agent_name TEXT NOT NULL,
    raw_payload TEXT NOT NULL,
    validation_error TEXT NOT NULL,
    repaired BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS approval_requests (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES research_projects(id) ON DELETE CASCADE,
    action_type TEXT NOT NULL,
    target_id TEXT NOT NULL,
    summary TEXT NOT NULL,
    estimated_cost_usd DOUBLE PRECISION NOT NULL DEFAULT 0.0,
    estimated_storage_mb DOUBLE PRECISION NOT NULL DEFAULT 0.0,
    status TEXT NOT NULL DEFAULT 'pending',
    reviewed_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_tasks_status ON tasks(status);
CREATE INDEX IF NOT EXISTS idx_relationships_subject ON relationships(subject_id);
CREATE INDEX IF NOT EXISTS idx_relationships_object ON relationships(object_id);
CREATE INDEX IF NOT EXISTS idx_budget_project ON budget_ledger(project_id);
CREATE INDEX IF NOT EXISTS idx_hypotheses_question ON hypotheses(question_id);
CREATE INDEX IF NOT EXISTS idx_experiments_question ON experiments(question_id);
