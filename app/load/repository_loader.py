import os
from datetime import date

import psycopg
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )


def load_repository(repository):
    query = """
        INSERT INTO repositories (
            repo_id,
            owner,
            name,
            description,
            language,
            license,
            size,
            created_at,
            updated_at,
            default_branch,
            html_url
        )
        VALUES (
            %(repo_id)s,
            %(owner)s,
            %(name)s,
            %(description)s,
            %(language)s,
            %(license)s,
            %(size)s,
            %(created_at)s,
            %(updated_at)s,
            %(default_branch)s,
            %(html_url)s
        )
        ON CONFLICT (repo_id)
        DO UPDATE SET
            owner = EXCLUDED.owner,
            name = EXCLUDED.name,
            description = EXCLUDED.description,
            language = EXCLUDED.language,
            license = EXCLUDED.license,
            size = EXCLUDED.size,
            updated_at = EXCLUDED.updated_at,
            default_branch = EXCLUDED.default_branch,
            html_url = EXCLUDED.html_url;
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, repository)


def load_repository_metrics(metrics):
    query = """
        INSERT INTO repository_metrics (
            repo_id,
            snapshot_date,
            stars,
            forks,
            watchers,
            open_issues
        )
        VALUES (
            %(repo_id)s,
            %(snapshot_date)s,
            %(stars)s,
            %(forks)s,
            %(watchers)s,
            %(open_issues)s
        )
        ON CONFLICT (repo_id, snapshot_date)
        DO UPDATE SET
            stars = EXCLUDED.stars,
            forks = EXCLUDED.forks,
            watchers = EXCLUDED.watchers,
            open_issues = EXCLUDED.open_issues;
    """

    metrics = {
        **metrics,
        "snapshot_date": date.today(),
    }

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, metrics)