# GitHub Open Source Analytics

A Python-based data engineering pipeline that extracts open-source repository data from the GitHub REST API, transforms it, and loads it into PostgreSQL for analytics.

## Architecture

```text
GitHub REST API
       ↓
    Extract
       ↓
   Transform
       ↓
      Load
       ↓
  PostgreSQL
       ↓
    Analytics
```

## Tech Stack

* Python 3.13
* GitHub REST API
* Requests
* PostgreSQL 16
* Psycopg
* Docker
* uv
* SQL
* Airflow *(planned)*

## Project Structure

```text
github-open-source-analytics/
├── app/
│   ├── extract/
│   │   └── github_client.py
│   ├── load/
│   │   └── repository_loader.py
│   ├── transform/
│   │   └── repository_transformer.py
│   └── main.py
├── dashboard/
├── data/
├── docker/
├── docs/
├── sql/
│   └── schema.sql
├── tests/
├── .env
├── .gitignore
├── docker-compose.yml
├── pyproject.toml
└── README.md
```

## Database Schema

The project uses two main tables.

### repositories

Stores stable repository information:

* `repo_id`
* `owner`
* `name`
* `description`
* `language`
* `license`
* `size`
* `created_at`
* `updated_at`
* `default_branch`
* `html_url`

### repository_metrics

Stores repository metrics as daily snapshots:

* `metric_id`
* `repo_id`
* `snapshot_date`
* `stars`
* `forks`
* `watchers`
* `open_issues`

A unique constraint on `(repo_id, snapshot_date)` prevents duplicate daily snapshots.

## Setup

### 1. Install dependencies

```powershell
uv sync
```

### 2. Configure environment variables

Create a `.env` file:

```env
GITHUB_TOKEN=your_github_token

DB_HOST=localhost
DB_PORT=5432
DB_NAME=github_analytics
DB_USER=postgres
DB_PASSWORD=postgres
```

Do not commit `.env` to Git.

### 3. Start PostgreSQL

```powershell
docker compose up -d
```

### 4. Create database tables

```powershell
Get-Content .\sql\schema.sql | docker exec -i github-analytics-postgres psql -U postgres -d github_analytics
```

### 5. Run the pipeline

```powershell
uv run python app/main.py
```

The pipeline:

1. Extracts repository data from GitHub.
2. Transforms the API response.
3. Loads repository information into PostgreSQL.
4. Stores daily repository metrics.

## Repositories

The current pipeline analyzes:

* microsoft/vscode
* torvalds/linux
* apache/airflow
* dbt-labs/dbt-core
* apache/spark
* apache/kafka
* pandas-dev/pandas
* dagster-io/dagster

## Data Loading

Repository records use an UPSERT strategy based on `repo_id`.

Metrics use an UPSERT strategy based on:

```text
(repo_id, snapshot_date)
```

This allows the pipeline to be executed repeatedly without creating duplicate daily metric records.

## Example Analytics Query

```sql
SELECT
    r.owner,
    r.name,
    m.snapshot_date,
    m.stars,
    m.forks,
    m.watchers,
    m.open_issues
FROM repositories r
JOIN repository_metrics m
    ON r.repo_id = m.repo_id
ORDER BY m.stars DESC;
```

## Verification

Check the number of loaded repositories:

```sql
SELECT COUNT(*) FROM repositories;
```

Check the number of metric snapshots:

```sql
SELECT COUNT(*) FROM repository_metrics;
```

For the current dataset, both should contain 8 records after the first successful pipeline run.

## Future Improvements

* Add Apache Airflow DAG for orchestration
* Add automated tests
* Add incremental extraction
* Add GitHub API pagination
* Add historical metric collection
* Add data quality checks
* Add analytical dashboards
* Add containerized application execution

## License

This project is intended for educational and portfolio purposes.
