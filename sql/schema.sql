CREATE TABLE IF NOT EXISTS repositories (
    repo_id BIGINT PRIMARY KEY,
    owner VARCHAR(255) NOT NULL,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    language VARCHAR(100),
    license VARCHAR(100),
    size BIGINT,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ,
    default_branch VARCHAR(255),
    html_url TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS repository_metrics (
    metric_id BIGSERIAL PRIMARY KEY,
    repo_id BIGINT NOT NULL,
    snapshot_date DATE NOT NULL,
    stars BIGINT NOT NULL,
    forks BIGINT NOT NULL,
    watchers BIGINT NOT NULL,
    open_issues BIGINT NOT NULL,

    CONSTRAINT fk_repository_metrics_repository
        FOREIGN KEY (repo_id)
        REFERENCES repositories(repo_id),

    CONSTRAINT uq_repository_metrics_snapshot
        UNIQUE (repo_id, snapshot_date)
);