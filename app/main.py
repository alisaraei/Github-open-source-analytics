from extract.github_client import get_repository
from transform.repository_transformer import transform_repository_metrics, transform_repository
from load.repository_loader import load_repository, load_repository_metrics

repositories = [
    ("microsoft", "vscode"),
    ("torvalds", "linux"),
    ("apache", "airflow"),
    ("dbt-labs", "dbt-core"),
    ("apache", "spark"),
    ("apache", "kafka"),
    ("pandas-dev", "pandas"),
    ("dagster-io", "dagster"),
]

for owner, repo in repositories:
    print(f"Repository {owner}/{repo}")

    data = get_repository(owner, repo)

    if data:
        repository = transform_repository(data)
        repository_metrics = transform_repository_metrics(data)

        load_repository(repository)
        load_repository_metrics(repository_metrics)

        print("Loaded successfully")

    else:
        print(f"Repository {owner}/{repo} failed")